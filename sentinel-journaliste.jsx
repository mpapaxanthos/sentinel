import { useState } from "react";

const INDICATORS = [
  { id: "interruption", label: "Interruptions répétées", weight: 3 },
  { id: "reformulation", label: "Reformulation abusive de la réponse", weight: 3 },
  { id: "temps_court", label: "Délai de réponse imposé < 15s", weight: 2 },
  { id: "question_double", label: "Questions multiples simultanées", weight: 2 },
  { id: "presuppose", label: "Présupposé négatif dans la question", weight: 2 },
  { id: "coupe_parole", label: "Coupe la parole avant la fin du raisonnement", weight: 3 },
  { id: "hors_sujet", label: "Redirection hors sujet pour déstabiliser", weight: 2 },
  { id: "fausse_citation", label: "Citation tronquée ou sortie de contexte", weight: 3 },
  { id: "soupir", label: "Soupirs / expressions de mépris non verbales", weight: 1 },
  { id: "biais_temps", label: "Temps de parole inégal manifeste", weight: 2 },
];

const MAX_SCORE = INDICATORS.reduce((s, i) => s + i.weight, 0);

function getLevel(score) {
  const pct = score / MAX_SCORE;
  if (pct < 0.3) return { label: "NEUTRE", color: "#22c55e", bg: "#052e16", glow: "#22c55e" };
  if (pct < 0.6) return { label: "ALERTE", color: "#f97316", bg: "#2c1106", glow: "#f97316" };
  return { label: "ABUS DÉTECTÉ", color: "#ef4444", bg: "#2d0707", glow: "#ef4444" };
}

function ScoreBar({ score }) {
  const pct = Math.round((score / MAX_SCORE) * 100);
  const level = getLevel(score);
  return (
    <div style={{ marginBottom: 28 }}>
      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "baseline", marginBottom: 8 }}>
        <span style={{ fontFamily: "'Courier New', monospace", fontSize: 11, color: "#6b7280", letterSpacing: 3, textTransform: "uppercase" }}>
          Indice de pression rhétorique
        </span>
        <span style={{ fontFamily: "'Courier New', monospace", fontSize: 13, color: level.color }}>{pct}%</span>
      </div>
      <div style={{ height: 8, background: "#1a1a1a", borderRadius: 4, overflow: "hidden", border: "1px solid #2a2a2a" }}>
        <div style={{
          height: "100%",
          width: `${pct}%`,
          background: `linear-gradient(90deg, ${level.color}88, ${level.color})`,
          borderRadius: 4,
          transition: "width 0.6s cubic-bezier(.4,0,.2,1), background 0.4s",
          boxShadow: `0 0 12px ${level.color}66`,
        }} />
      </div>
    </div>
  );
}

function StatusBadge({ level }) {
  return (
    <div style={{
      display: "inline-flex",
      alignItems: "center",
      gap: 10,
      padding: "10px 22px",
      borderRadius: 4,
      border: `1px solid ${level.color}55`,
      background: level.bg,
      boxShadow: `0 0 24px ${level.glow}33`,
      transition: "all 0.4s",
    }}>
      <div style={{
        width: 10, height: 10, borderRadius: "50%",
        background: level.color,
        boxShadow: `0 0 8px ${level.color}`,
        animation: level.label !== "NEUTRE" ? "pulse 1.4s infinite" : "none",
      }} />
      <span style={{
        fontFamily: "'Courier New', monospace",
        fontSize: 13,
        fontWeight: 700,
        color: level.color,
        letterSpacing: 3,
      }}>{level.label}</span>
    </div>
  );
}

export default function App() {
  const [checked, setChecked] = useState({});
  const [context, setContext] = useState("");
  const [aiResult, setAiResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const score = INDICATORS.reduce((s, i) => s + (checked[i.id] ? i.weight : 0), 0);
  const level = getLevel(score);
  const activeCount = Object.values(checked).filter(Boolean).length;

  const toggle = (id) => setChecked(prev => ({ ...prev, [id]: !prev[id] }));

  const analyzeWithAI = async () => {
    if (!context.trim()) return;
    setLoading(true);
    setAiResult(null);
    try {
      const activeIndicators = INDICATORS.filter(i => checked[i.id]).map(i => i.label);
      const prompt = `Tu es un expert en analyse rhétorique et déontologie journalistique. Analyse cet échange/contexte d'interview :

"${context}"

Indicateurs de pression déjà cochés par l'utilisateur : ${activeIndicators.length > 0 ? activeIndicators.join(", ") : "aucun"}.

Réponds UNIQUEMENT en JSON avec ce format exact (sans markdown) :
{
  "verdict": "NEUTRE" | "ALERTE" | "ABUS DÉTECTÉ",
  "techniques": ["liste des techniques rhétoriques détectées"],
  "analyse": "2-3 phrases d'analyse concise",
  "conseil": "conseil pratique pour l'interviewé"
}`;

      const response = await fetch("https://api.anthropic.com/v1/messages", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          model: "claude-sonnet-4-20250514",
          max_tokens: 1000,
          messages: [{ role: "user", content: prompt }]
        })
      });
      const data = await response.json();
      const text = data.content?.find(b => b.type === "text")?.text || "";
      const clean = text.replace(/```json|```/g, "").trim();
      setAiResult(JSON.parse(clean));
    } catch (e) {
      setAiResult({ verdict: "Erreur", techniques: [], analyse: "Impossible d'analyser.", conseil: "" });
    }
    setLoading(false);
  };

  const reset = () => { setChecked({}); setContext(""); setAiResult(null); };

  const aiLevel = aiResult ? getLevel(
    aiResult.verdict === "ABUS DÉTECTÉ" ? MAX_SCORE :
    aiResult.verdict === "ALERTE" ? MAX_SCORE * 0.45 : 0
  ) : null;

  return (
    <div style={{
      minHeight: "100vh",
      background: "#0a0a0a",
      color: "#e5e5e5",
      fontFamily: "'Georgia', serif",
      padding: "40px 20px",
    }}>
      <style>{`
        @keyframes pulse { 0%,100%{opacity:1} 50%{opacity:.4} }
        @keyframes fadeIn { from{opacity:0;transform:translateY(8px)} to{opacity:1;transform:none} }
        .check-row:hover { background: #141414 !important; }
        .check-row input[type=checkbox] { accent-color: #e5e5e5; width:16px; height:16px; cursor:pointer; }
        textarea { resize: vertical; }
        textarea:focus { outline: none; border-color: #444 !important; }
        .btn:hover { opacity: 0.85; transform: translateY(-1px); }
        .btn:active { transform: none; }
      `}</style>

      <div style={{ maxWidth: 680, margin: "0 auto" }}>
        {/* Header */}
        <div style={{ marginBottom: 40, borderBottom: "1px solid #1f1f1f", paddingBottom: 28 }}>
          <div style={{ fontFamily: "'Courier New', monospace", fontSize: 10, color: "#4a4a4a", letterSpacing: 4, marginBottom: 12 }}>
            OUTIL D'ANALYSE
          </div>
          <h1 style={{ margin: "0 0 6px", fontSize: 26, fontWeight: 400, letterSpacing: -0.5, color: "#f0f0f0" }}>
            Sentinel — Code Rhétorique
          </h1>
          <p style={{ margin: 0, fontSize: 13, color: "#555", lineHeight: 1.7 }}>
            Détection des abus de pouvoir journalistique dans l'interview
          </p>
        </div>

        {/* Status + Bar */}
        <div style={{ marginBottom: 32 }}>
          <div style={{ marginBottom: 16 }}>
            <StatusBadge level={level} />
          </div>
          <ScoreBar score={score} />
          <div style={{ fontFamily: "'Courier New', monospace", fontSize: 11, color: "#3a3a3a" }}>
            {activeCount} indicateur{activeCount > 1 ? "s" : ""} actif{activeCount > 1 ? "s" : ""} · Score {score}/{MAX_SCORE}
          </div>
        </div>

        {/* Checklist */}
        <div style={{
          border: "1px solid #1f1f1f",
          borderRadius: 6,
          overflow: "hidden",
          marginBottom: 32,
        }}>
          <div style={{
            padding: "12px 18px",
            background: "#111",
            borderBottom: "1px solid #1f1f1f",
            fontFamily: "'Courier New', monospace",
            fontSize: 10,
            color: "#444",
            letterSpacing: 3,
          }}>
            INDICATEURS DE PRESSION RHÉTORIQUE
          </div>
          {INDICATORS.map((ind, i) => (
            <div
              key={ind.id}
              className="check-row"
              onClick={() => toggle(ind.id)}
              style={{
                display: "flex",
                alignItems: "center",
                gap: 14,
                padding: "13px 18px",
                cursor: "pointer",
                borderBottom: i < INDICATORS.length - 1 ? "1px solid #141414" : "none",
                background: checked[ind.id] ? "#0f1a0f" : "transparent",
                transition: "background 0.2s",
              }}
            >
              <input
                type="checkbox"
                checked={!!checked[ind.id]}
                onChange={() => toggle(ind.id)}
                onClick={e => e.stopPropagation()}
              />
              <span style={{
                flex: 1,
                fontSize: 13.5,
                color: checked[ind.id] ? "#d1fae5" : "#9a9a9a",
                lineHeight: 1.4,
                transition: "color 0.2s",
              }}>
                {ind.label}
              </span>
              <span style={{
                fontFamily: "'Courier New', monospace",
                fontSize: 10,
                color: checked[ind.id] ? "#22c55e88" : "#2a2a2a",
                letterSpacing: 1,
              }}>
                ×{ind.weight}
              </span>
            </div>
          ))}
        </div>

        {/* AI Analysis Zone */}
        <div style={{
          border: "1px solid #1f1f1f",
          borderRadius: 6,
          overflow: "hidden",
          marginBottom: 24,
        }}>
          <div style={{
            padding: "12px 18px",
            background: "#111",
            borderBottom: "1px solid #1f1f1f",
            fontFamily: "'Courier New', monospace",
            fontSize: 10,
            color: "#444",
            letterSpacing: 3,
          }}>
            ANALYSE IA — CONTEXTE DE L'ÉCHANGE
          </div>
          <div style={{ padding: 18 }}>
            <textarea
              value={context}
              onChange={e => setContext(e.target.value)}
              placeholder="Collez ici un extrait de transcript, une description de l'échange ou des notes d'observation…"
              rows={5}
              style={{
                width: "100%",
                background: "#0d0d0d",
                border: "1px solid #222",
                borderRadius: 4,
                color: "#ccc",
                fontSize: 13,
                fontFamily: "Georgia, serif",
                padding: "12px 14px",
                lineHeight: 1.6,
                boxSizing: "border-box",
              }}
            />
            <div style={{ marginTop: 12, display: "flex", gap: 10 }}>
              <button
                className="btn"
                onClick={analyzeWithAI}
                disabled={loading || !context.trim()}
                style={{
                  padding: "9px 22px",
                  background: context.trim() && !loading ? "#f0f0f0" : "#1a1a1a",
                  color: context.trim() && !loading ? "#0a0a0a" : "#333",
                  border: "none",
                  borderRadius: 4,
                  cursor: context.trim() && !loading ? "pointer" : "not-allowed",
                  fontFamily: "'Courier New', monospace",
                  fontSize: 11,
                  letterSpacing: 2,
                  transition: "all 0.2s",
                }}
              >
                {loading ? "ANALYSE…" : "ANALYSER"}
              </button>
              <button
                className="btn"
                onClick={reset}
                style={{
                  padding: "9px 18px",
                  background: "transparent",
                  color: "#444",
                  border: "1px solid #222",
                  borderRadius: 4,
                  cursor: "pointer",
                  fontFamily: "'Courier New', monospace",
                  fontSize: 11,
                  letterSpacing: 2,
                  transition: "all 0.2s",
                }}
              >
                RESET
              </button>
            </div>
          </div>

          {/* AI Result */}
          {aiResult && (
            <div style={{
              borderTop: "1px solid #1f1f1f",
              padding: 18,
              animation: "fadeIn 0.4s ease",
            }}>
              <div style={{ marginBottom: 14 }}>
                <StatusBadge level={aiLevel} />
              </div>
              {aiResult.techniques?.length > 0 && (
                <div style={{ marginBottom: 14 }}>
                  <div style={{ fontFamily: "'Courier New', monospace", fontSize: 10, color: "#444", letterSpacing: 3, marginBottom: 8 }}>
                    TECHNIQUES DÉTECTÉES
                  </div>
                  <div style={{ display: "flex", flexWrap: "wrap", gap: 6 }}>
                    {aiResult.techniques.map((t, i) => (
                      <span key={i} style={{
                        padding: "4px 10px",
                        background: "#1a1a1a",
                        border: `1px solid ${aiLevel.color}33`,
                        borderRadius: 3,
                        fontSize: 12,
                        color: aiLevel.color,
                        fontFamily: "'Courier New', monospace",
                      }}>{t}</span>
                    ))}
                  </div>
                </div>
              )}
              <div style={{ marginBottom: 12 }}>
                <div style={{ fontFamily: "'Courier New', monospace", fontSize: 10, color: "#444", letterSpacing: 3, marginBottom: 6 }}>
                  ANALYSE
                </div>
                <p style={{ margin: 0, fontSize: 13, color: "#aaa", lineHeight: 1.7 }}>{aiResult.analyse}</p>
              </div>
              {aiResult.conseil && (
                <div style={{
                  padding: "12px 14px",
                  background: "#0d1a0d",
                  border: "1px solid #1a3a1a",
                  borderRadius: 4,
                }}>
                  <div style={{ fontFamily: "'Courier New', monospace", fontSize: 10, color: "#22c55e88", letterSpacing: 3, marginBottom: 4 }}>
                    CONSEIL
                  </div>
                  <p style={{ margin: 0, fontSize: 13, color: "#86efac", lineHeight: 1.6 }}>{aiResult.conseil}</p>
                </div>
              )}
            </div>
          )}
        </div>

        {/* Legend */}
        <div style={{
          display: "flex",
          gap: 20,
          padding: "14px 18px",
          background: "#0d0d0d",
          border: "1px solid #141414",
          borderRadius: 6,
          flexWrap: "wrap",
        }}>
          {[
            { color: "#22c55e", label: "Vert — Conduite neutre" },
            { color: "#f97316", label: "Orange — Pression notable" },
            { color: "#ef4444", label: "Rouge — Abus caractérisé" },
          ].map(({ color, label }) => (
            <div key={color} style={{ display: "flex", alignItems: "center", gap: 8 }}>
              <div style={{ width: 8, height: 8, borderRadius: "50%", background: color, boxShadow: `0 0 6px ${color}` }} />
              <span style={{ fontSize: 11, color: "#4a4a4a", fontFamily: "'Courier New', monospace" }}>{label}</span>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}
