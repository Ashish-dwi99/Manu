import { useQuery } from "@tanstack/react-query";
import { useState } from "react";

import { api } from "../api.js";
import { formatDate } from "../model.js";
import { Loading, SectionHead } from "./common.jsx";

const STATE_TEXT = { ready: "Ready", waiting: "Not yet due", unknown: "No word", at_risk: "At risk", blocked: "Blocked" };

function hoursText(h) {
  if (h < 0) return "past";
  if (h < 24) return `in ${Math.round(h)}h`;
  return `in ${Math.round(h / 24)}d`;
}

function timeText(iso) {
  return new Date(iso).toLocaleTimeString("en-IN", { hour: "2-digit", minute: "2-digit", hour12: false, timeZone: "Asia/Kolkata" });
}

function Chip({ state, children }) {
  return <span className={`mn-state ${state}`}>{children}</span>;
}

/** One row per hearing: the court's own question is "can this date go ahead". */
function HearingRow({ row, labels, open, onToggle }) {
  const { hearing: h, readiness: r, entities } = row;
  return (
    <li className={`mn-court-row ${r.overall} ${open ? "open" : ""}`}>
      <button type="button" className="mn-court-head" aria-expanded={open} onClick={onToggle}>
        <span className="mn-court-time">
          <strong>{timeText(h.at)}</strong>
          <small>{formatDate(h.at.slice(0, 10))}</small>
          <small className={`mn-when ${r.window === "t24" ? "red" : r.window === "t72" ? "amber" : ""}`}>{hoursText(r.hours_to_hearing)}</small>
        </span>
        <span className="mn-row-main">
          <span className="mn-row-title plain">{h.title}</span>
          <span className="mn-row-sub">
            {h.hall} · item {h.item_no} · {h.purpose}
          </span>
          <span className="mn-entity-strip">
            {Object.entries(entities).map(([kind, state]) => (
              <Chip key={kind} state={state}>
                {labels[kind]}: {STATE_TEXT[state]}
              </Chip>
            ))}
          </span>
        </span>
        <span className="mn-court-verdict">
          <Chip state={r.overall}>{r.overall === "ready" ? "Can proceed" : STATE_TEXT[r.overall]}</Chip>
          {r.blockers + r.unknown ? <small>{r.blockers + r.unknown} open</small> : null}
        </span>
      </button>
      {open ? <HearingDetail row={row} labels={labels} /> : null}
    </li>
  );
}

function HearingDetail({ row, labels }) {
  const { readiness: r, events } = row;
  return (
    <div className="mn-court-detail">
      {r.flags.length ? (
        <ul className="mn-court-flags">
          {r.flags.map((f) => (
            <li key={f}>{f}</li>
          ))}
        </ul>
      ) : null}
      <h3>What this date needs</h3>
      <table className="mn-court-table">
        <thead>
          <tr>
            <th>Need</th>
            <th>Status</th>
            <th>Basis</th>
            <th>Who a person could ask</th>
          </tr>
        </thead>
        <tbody>
          {r.checks.map((c) => (
            <tr key={`${c.code}:${c.subject}`}>
              <td>
                {c.label}
                {c.subject ? <small> · {c.subject}</small> : null}
                <small className="block">{labels[c.entity]}</small>
              </td>
              <td>
                <Chip state={c.state}>{STATE_TEXT[c.state]}</Chip>
                <small className="block">{c.detail}</small>
              </td>
              <td>
                <small>{row.basisLabels[c.basis]}</small>
                {c.as_of ? <small className="block">{formatDate(c.as_of.slice(0, 10))}</small> : null}
              </td>
              <td>
                <small>{c.state === "ready" || c.state === "waiting" ? "" : c.ask}</small>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
      <h3>What the entities reported on this case</h3>
      <ol className="mn-court-events">
        {events.map((e) => (
          <li key={e.id}>
            <span className="mn-faint">{formatDate(e.at.slice(0, 10))}</span>
            <span className="mn-kind tone-blue">{labels[e.entity]}</span>
            <span>{e.summary}</span>
            <small className="mono">{e.source?.connector === "mock" ? "demo" : e.source?.connector}</small>
          </li>
        ))}
      </ol>
    </div>
  );
}

function Clocks({ clocks }) {
  return (
    <div className="mn-block">
      <SectionHead>Statutory clocks (examples)</SectionHead>
      <ol className="mn-rows">
        {clocks.map((c) => (
          <li key={c.code} className="mn-clock">
            <span className={`mn-state ${c.state === "overdue" ? "blocked" : c.state === "due_soon" ? "at_risk" : c.state === "met" ? "ready" : "waiting"}`}>
              {c.state === "overdue" ? "Overdue" : c.state === "due_soon" ? "Due soon" : c.state === "met" ? "Met" : "Running"}
            </span>
            <span className="mn-row-main">
              <span className="mn-row-title plain">
                {c.label} <small>· {c.section}</small>
              </span>
              <span className="mn-row-sub">
                {c.working}, from {c.starts_from}. {c.verified ? "" : "Period not yet checked against the section."}
              </span>
            </span>
          </li>
        ))}
      </ol>
    </div>
  );
}

export function CourtView({ today }) {
  const query = useQuery({ queryKey: ["court", today], queryFn: () => api.courtOverview(today) });
  const [openId, setOpenId] = useState(undefined);
  const data = query.data;
  const firstOpen = data?.hearings.find((r) => r.readiness.overall !== "ready")?.hearing.id ?? null;
  const shown = openId === undefined ? firstOpen : openId;
  return (
    <section className="mn-sheet">
      <div className="mn-home">
        <p className="mn-eyebrow">{data?.court || "The court, and everyone its dates depend on"}</p>
        <h1 className="mn-display">Court view</h1>
        {data?.mock ? <p className="mn-demo-note">{data.note}</p> : null}
        <Loading query={query}>
          {data ? (
            <>
              <div className="mn-court-summary">
                {["blocked", "at_risk", "unknown", "waiting", "ready"].map((s) => (
                  <div key={s} className={`mn-state-count ${s}`}>
                    <strong>{data.summary[s]}</strong>
                    <span>{s === "ready" ? "Can proceed" : STATE_TEXT[s]}</span>
                  </div>
                ))}
              </div>
              <div className="mn-block">
                <SectionHead>Hearings, next five days</SectionHead>
                <ol className="mn-court-list">
                  {data.hearings.map((row) => (
                    <HearingRow
                      key={row.hearing.id}
                      row={{ ...row, basisLabels: data.basis_labels }}
                      labels={data.entity_labels}
                      open={shown === row.hearing.id}
                      onToggle={() => setOpenId(shown === row.hearing.id ? null : row.hearing.id)}
                    />
                  ))}
                </ol>
              </div>
              <Clocks clocks={data.clocks} />
              <p className="mn-faint">
                Manu states what each entity has reported and who a person could ask. It does not list, adjourn or contact anyone, and no word is never shown as ready.
              </p>
            </>
          ) : null}
        </Loading>
      </div>
    </section>
  );
}
