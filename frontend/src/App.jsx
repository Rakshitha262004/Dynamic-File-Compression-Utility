import { useState, useRef } from "react";

const API = "http://localhost:8000";

// ── tiny helpers ──────────────────────────────────────────────
function Badge({ children, color = "accent" }) {
  const c = color === "accent" ? "#00ff88" : "#ff6b35";
  return (
    <span style={{
      background: `${c}18`, color: c, border: `1px solid ${c}40`,
      borderRadius: 4, padding: "2px 10px", fontSize: 11,
      fontFamily: "var(--mono)", fontWeight: 700, letterSpacing: 1
    }}>{children}</span>
  );
}

function StatCard({ label, value, sub }) {
  return (
    <div style={{
      background: "#12121a", border: "1px solid #1e1e2e",
      borderRadius: 12, padding: "20px 24px", flex: 1, minWidth: 140
    }}>
      <div style={{ color: "#666680", fontSize: 11, fontFamily: "var(--mono)", marginBottom: 8, letterSpacing: 1 }}>
        {label}
      </div>
      <div style={{ fontSize: 28, fontWeight: 800, color: "#00ff88", lineHeight: 1 }}>{value}</div>
      {sub && <div style={{ color: "#666680", fontSize: 12, marginTop: 6 }}>{sub}</div>}
    </div>
  );
}

function Table({ headers, rows, accent = "#00ff88" }) {
  return (
    <div style={{ overflowX: "auto" }}>
      <table style={{ width: "100%", borderCollapse: "collapse", fontFamily: "var(--mono)", fontSize: 13 }}>
        <thead>
          <tr>
            {headers.map(h => (
              <th key={h} style={{
                textAlign: "left", padding: "10px 16px",
                borderBottom: `1px solid #1e1e2e`, color: "#666680",
                fontWeight: 700, letterSpacing: 1, fontSize: 11
              }}>{h}</th>
            ))}
          </tr>
        </thead>
        <tbody>
          {rows.map((row, i) => (
            <tr key={i} style={{ borderBottom: "1px solid #1e1e2e0a" }}>
              {row.map((cell, j) => (
                <td key={j} style={{
                  padding: "9px 16px",
                  color: j === 1 ? accent : "#e8e8f0",
                  fontWeight: j === 1 ? 700 : 400
                }}>{cell}</td>
              ))}
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

// ── main app ──────────────────────────────────────────────────
export default function App() {
  const [tab, setTab] = useState("compress");
  const [dragging, setDragging] = useState(false);
  const [file, setFile] = useState(null);
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [error, setError] = useState("");
  const [decompressFile, setDecompressFile] = useState(null);
  const [decompressResult, setDecompressResult] = useState("");
  const [decompressError, setDecompressError] = useState("");
  const [decompressLoading, setDecompressLoading] = useState(false);
  const inputRef = useRef();
  const decompressRef = useRef();

  // ── compress ─────────────────────────────────────────────
  function handleDrop(e) {
    e.preventDefault(); setDragging(false);
    const f = e.dataTransfer.files[0];
    if (f) { setFile(f); setResult(null); setError(""); }
  }

  async function handleCompress() {
    if (!file) return;
    setLoading(true); setError(""); setResult(null);
    const form = new FormData();
    form.append("file", file);
    try {
      const res = await fetch(`${API}/compress`, { method: "POST", body: form });
      const data = await res.json();
      if (!res.ok) throw new Error(data.detail || "Compression failed");
      setResult(data);
    } catch (e) {
      setError(e.message);
    } finally {
      setLoading(false);
    }
  }

  function downloadCompressed() {
    if (!result) return;
    const bytes = new Uint8Array(result.compressed_bytes);
    const blob = new Blob([bytes], { type: "application/octet-stream" });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = (file?.name?.replace(".txt", "") || "compressed") + ".huff";
    a.click();
    URL.revokeObjectURL(url);
  }

  // ── decompress ───────────────────────────────────────────
  async function handleDecompress() {
    if (!decompressFile) return;
    setDecompressLoading(true); setDecompressError(""); setDecompressResult("");
    const form = new FormData();
    form.append("file", decompressFile);
    try {
      const res = await fetch(`${API}/decompress`, { method: "POST", body: form });
      if (!res.ok) {
        const data = await res.json();
        throw new Error(data.detail || "Decompression failed");
      }
      const text = await res.text();
      setDecompressResult(text);
    } catch (e) {
      setDecompressError(e.message);
    } finally {
      setDecompressLoading(false);
    }
  }

  function downloadRecovered() {
    const blob = new Blob([decompressResult], { type: "text/plain" });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url; a.download = "recovered.txt"; a.click();
    URL.revokeObjectURL(url);
  }

  // ── render ───────────────────────────────────────────────
  return (
    <div style={{ minHeight: "100vh", background: "#0a0a0f" }}>

      {/* Header */}
      <div style={{
        borderBottom: "1px solid #1e1e2e", padding: "0 40px",
        display: "flex", alignItems: "center", justifyContent: "space-between",
        height: 64, position: "sticky", top: 0, background: "#0a0a0fee",
        backdropFilter: "blur(12px)", zIndex: 100
      }}>
        <div style={{ display: "flex", alignItems: "center", gap: 12 }}>
          <div style={{
            width: 32, height: 32, background: "#00ff88",
            borderRadius: 8, display: "flex", alignItems: "center",
            justifyContent: "center", fontSize: 16
          }}>⟁</div>
          <span style={{ fontFamily: "var(--sans)", fontWeight: 800, fontSize: 20, letterSpacing: -0.5 }}>
            HuffZip
          </span>
          <Badge>DSA PROJECT</Badge>
        </div>
        <div style={{ fontFamily: "var(--mono)", fontSize: 12, color: "#666680" }}>
          Huffman Coding · Min-Heap · Binary Tree
        </div>
      </div>

      {/* Hero */}
      <div style={{ textAlign: "center", padding: "60px 40px 40px" }}>
        <div style={{
          display: "inline-block", background: "#00ff8812", border: "1px solid #00ff8830",
          borderRadius: 100, padding: "4px 16px", marginBottom: 20,
          fontFamily: "var(--mono)", fontSize: 11, color: "#00ff88", letterSpacing: 2
        }}>LOSSLESS FILE COMPRESSION</div>
        <h1 style={{
          fontSize: "clamp(36px, 6vw, 72px)", fontWeight: 800,
          lineHeight: 1.05, letterSpacing: -2, marginBottom: 16
        }}>
          Compress files with<br />
          <span style={{ color: "#00ff88" }}>Huffman Coding</span>
        </h1>
        <p style={{ color: "#666680", fontSize: 16, maxWidth: 500, margin: "0 auto 40px" }}>
          Upload a .txt file. The algorithm builds a Huffman Tree, assigns
          shorter codes to frequent characters, and compresses your file.
        </p>

        {/* Tabs */}
        <div style={{
          display: "inline-flex", background: "#12121a",
          border: "1px solid #1e1e2e", borderRadius: 10, padding: 4, gap: 4
        }}>
          {["compress", "decompress"].map(t => (
            <button key={t} onClick={() => setTab(t)} style={{
              background: tab === t ? "#00ff88" : "transparent",
              color: tab === t ? "#0a0a0f" : "#666680",
              border: "none", borderRadius: 8, padding: "8px 24px",
              fontFamily: "var(--sans)", fontWeight: 700, fontSize: 14,
              cursor: "pointer", transition: "all 0.2s", textTransform: "capitalize"
            }}>{t}</button>
          ))}
        </div>
      </div>

      <div style={{ maxWidth: 1000, margin: "0 auto", padding: "0 24px 80px" }}>

        {/* ── COMPRESS TAB ── */}
        {tab === "compress" && (
          <div>
            {/* Drop Zone */}
            <div
              onDragOver={e => { e.preventDefault(); setDragging(true); }}
              onDragLeave={() => setDragging(false)}
              onDrop={handleDrop}
              onClick={() => inputRef.current.click()}
              style={{
                border: `2px dashed ${dragging ? "#00ff88" : file ? "#00ff8860" : "#1e1e2e"}`,
                borderRadius: 16, padding: "48px 24px", textAlign: "center",
                cursor: "pointer", transition: "all 0.2s",
                background: dragging ? "#00ff8806" : "transparent",
                marginBottom: 24
              }}
            >
              <input ref={inputRef} type="file" accept=".txt"
                style={{ display: "none" }}
                onChange={e => { setFile(e.target.files[0]); setResult(null); setError(""); }} />
              <div style={{ fontSize: 40, marginBottom: 12 }}>
                {file ? "📄" : "⬆"}
              </div>
              {file ? (
                <div>
                  <div style={{ fontWeight: 700, fontSize: 18, marginBottom: 4 }}>{file.name}</div>
                  <div style={{ color: "#666680", fontFamily: "var(--mono)", fontSize: 13 }}>
                    {(file.size / 1024).toFixed(2)} KB · Click to change
                  </div>
                </div>
              ) : (
                <div>
                  <div style={{ fontWeight: 700, fontSize: 18, marginBottom: 4 }}>
                    Drop your .txt file here
                  </div>
                  <div style={{ color: "#666680", fontSize: 14 }}>or click to browse</div>
                </div>
              )}
            </div>

            {error && (
              <div style={{
                background: "#ff6b3512", border: "1px solid #ff6b3540",
                borderRadius: 10, padding: "14px 20px", marginBottom: 20,
                color: "#ff6b35", fontFamily: "var(--mono)", fontSize: 13
              }}>⚠ {error}</div>
            )}

            <button onClick={handleCompress} disabled={!file || loading} style={{
              width: "100%", background: file && !loading ? "#00ff88" : "#1e1e2e",
              color: file && !loading ? "#0a0a0f" : "#666680",
              border: "none", borderRadius: 12, padding: "16px",
              fontFamily: "var(--sans)", fontWeight: 800, fontSize: 16,
              cursor: file && !loading ? "pointer" : "not-allowed", transition: "all 0.2s",
              marginBottom: 32
            }}>
              {loading ? "Compressing..." : "Compress File →"}
            </button>

            {/* Results */}
            {result && (
              <div style={{ animation: "fadeIn 0.4s ease" }}>
                <style>{`@keyframes fadeIn { from { opacity:0; transform:translateY(16px) } to { opacity:1; transform:translateY(0) } }`}</style>

                {/* Stats row */}
                <div style={{ display: "flex", gap: 16, flexWrap: "wrap", marginBottom: 24 }}>
                  <StatCard label="SPACE SAVED" value={`${result.space_saved}%`} sub="less storage used" />
                  <StatCard label="RATIO" value={`${result.ratio}:1`} sub="compression ratio" />
                  <StatCard label="ORIGINAL" value={`${result.original_size}B`} sub="bytes before" />
                  <StatCard label="COMPRESSED" value={`${result.compressed_size}B`} sub="bytes after" />
                  <StatCard label="UNIQUE CHARS" value={result.unique_chars} sub={`of ${result.total_chars} total`} />
                </div>

                {/* Visual bar */}
                <div style={{
                  background: "#12121a", border: "1px solid #1e1e2e",
                  borderRadius: 12, padding: "20px 24px", marginBottom: 24
                }}>
                  <div style={{ display: "flex", justifyContent: "space-between", marginBottom: 10, fontSize: 13, color: "#666680" }}>
                    <span>Original size</span>
                    <span>Compressed size</span>
                  </div>
                  <div style={{ height: 12, background: "#1e1e2e", borderRadius: 6, overflow: "hidden", position: "relative" }}>
                    <div style={{
                      position: "absolute", left: 0, top: 0, height: "100%",
                      width: `${Math.min((result.compressed_size / result.original_size) * 100, 100)}%`,
                      background: "linear-gradient(90deg, #00ff88, #00cc6a)",
                      borderRadius: 6, transition: "width 1s ease"
                    }} />
                  </div>
                  <div style={{ marginTop: 10, textAlign: "center", color: "#00ff88", fontWeight: 800, fontFamily: "var(--mono)" }}>
                    Reduced to {Math.round((result.compressed_size / result.original_size) * 100)}% of original size
                  </div>
                </div>

                {/* Download */}
                <button onClick={downloadCompressed} style={{
                  width: "100%", background: "transparent",
                  border: "2px solid #00ff88", color: "#00ff88",
                  borderRadius: 12, padding: "14px",
                  fontFamily: "var(--sans)", fontWeight: 800, fontSize: 15,
                  cursor: "pointer", marginBottom: 32, transition: "all 0.2s"
                }}>
                  ↓ Download .huff Compressed File
                </button>

                {/* Huffman Codes Table */}
                <div style={{
                  background: "#12121a", border: "1px solid #1e1e2e",
                  borderRadius: 12, overflow: "hidden", marginBottom: 24
                }}>
                  <div style={{
                    padding: "16px 20px", borderBottom: "1px solid #1e1e2e",
                    display: "flex", alignItems: "center", gap: 10
                  }}>
                    <span style={{ fontWeight: 700, fontSize: 15 }}>Huffman Codes</span>
                    <Badge>BINARY CODES</Badge>
                  </div>
                  <Table
                    headers={["CHAR", "BINARY CODE", "FREQ", "BITS"]}
                    rows={result.codes_table.slice(0, 15).map(r => [r.char, r.code, r.freq, r.bits])}
                    accent="#00ff88"
                  />
                  {result.codes_table.length > 15 && (
                    <div style={{ padding: "12px 20px", color: "#666680", fontSize: 12, fontFamily: "var(--mono)" }}>
                      + {result.codes_table.length - 15} more characters...
                    </div>
                  )}
                </div>

                {/* Frequency Table */}
                <div style={{
                  background: "#12121a", border: "1px solid #1e1e2e",
                  borderRadius: 12, overflow: "hidden"
                }}>
                  <div style={{
                    padding: "16px 20px", borderBottom: "1px solid #1e1e2e",
                    display: "flex", alignItems: "center", gap: 10
                  }}>
                    <span style={{ fontWeight: 700, fontSize: 15 }}>Character Frequencies</span>
                    <Badge color="accent2">HASHMAP</Badge>
                  </div>
                  <Table
                    headers={["CHAR", "COUNT"]}
                    rows={result.freq_table.slice(0, 15).map(r => [r.char, r.count])}
                    accent="#ff6b35"
                  />
                  {result.freq_table.length > 15 && (
                    <div style={{ padding: "12px 20px", color: "#666680", fontSize: 12, fontFamily: "var(--mono)" }}>
                      + {result.freq_table.length - 15} more characters...
                    </div>
                  )}
                </div>
              </div>
            )}
          </div>
        )}

        {/* ── DECOMPRESS TAB ── */}
        {tab === "decompress" && (
          <div>
            <div
              onClick={() => decompressRef.current.click()}
              style={{
                border: `2px dashed ${decompressFile ? "#ff6b3560" : "#1e1e2e"}`,
                borderRadius: 16, padding: "48px 24px", textAlign: "center",
                cursor: "pointer", transition: "all 0.2s", marginBottom: 24
              }}
            >
              <input ref={decompressRef} type="file" accept=".huff"
                style={{ display: "none" }}
                onChange={e => {
                  setDecompressFile(e.target.files[0]);
                  setDecompressResult(""); setDecompressError("");
                }} />
              <div style={{ fontSize: 40, marginBottom: 12 }}>
                {decompressFile ? "📦" : "⬇"}
              </div>
              {decompressFile ? (
                <div>
                  <div style={{ fontWeight: 700, fontSize: 18, marginBottom: 4 }}>{decompressFile.name}</div>
                  <div style={{ color: "#666680", fontFamily: "var(--mono)", fontSize: 13 }}>
                    {(decompressFile.size / 1024).toFixed(2)} KB · Click to change
                  </div>
                </div>
              ) : (
                <div>
                  <div style={{ fontWeight: 700, fontSize: 18, marginBottom: 4 }}>
                    Drop your .huff file here
                  </div>
                  <div style={{ color: "#666680", fontSize: 14 }}>or click to browse</div>
                </div>
              )}
            </div>

            {decompressError && (
              <div style={{
                background: "#ff6b3512", border: "1px solid #ff6b3540",
                borderRadius: 10, padding: "14px 20px", marginBottom: 20,
                color: "#ff6b35", fontFamily: "var(--mono)", fontSize: 13
              }}>⚠ {decompressError}</div>
            )}

            <button onClick={handleDecompress} disabled={!decompressFile || decompressLoading} style={{
              width: "100%",
              background: decompressFile && !decompressLoading ? "#ff6b35" : "#1e1e2e",
              color: decompressFile && !decompressLoading ? "#fff" : "#666680",
              border: "none", borderRadius: 12, padding: "16px",
              fontFamily: "var(--sans)", fontWeight: 800, fontSize: 16,
              cursor: decompressFile && !decompressLoading ? "pointer" : "not-allowed",
              marginBottom: 32, transition: "all 0.2s"
            }}>
              {decompressLoading ? "Decompressing..." : "Decompress File →"}
            </button>

            {decompressResult && (
              <div style={{ animation: "fadeIn 0.4s ease" }}>
                <style>{`@keyframes fadeIn { from { opacity:0; transform:translateY(16px) } to { opacity:1; transform:translateY(0) } }`}</style>

                <div style={{
                  background: "#00ff8810", border: "1px solid #00ff8840",
                  borderRadius: 10, padding: "14px 20px", marginBottom: 20,
                  color: "#00ff88", fontFamily: "var(--mono)", fontSize: 13
                }}>
                  ✓ Decompression successful — file recovered losslessly
                </div>

                <div style={{
                  background: "#12121a", border: "1px solid #1e1e2e",
                  borderRadius: 12, overflow: "hidden", marginBottom: 20
                }}>
                  <div style={{ padding: "14px 20px", borderBottom: "1px solid #1e1e2e", fontWeight: 700 }}>
                    Recovered Text Preview
                  </div>
                  <pre style={{
                    padding: "20px", fontFamily: "var(--mono)", fontSize: 13,
                    color: "#e8e8f0", whiteSpace: "pre-wrap", wordBreak: "break-word",
                    maxHeight: 300, overflowY: "auto", lineHeight: 1.6
                  }}>
                    {decompressResult.slice(0, 1000)}
                    {decompressResult.length > 1000 && "\n\n... (truncated, download for full content)"}
                  </pre>
                </div>

                <button onClick={downloadRecovered} style={{
                  width: "100%", background: "transparent",
                  border: "2px solid #ff6b35", color: "#ff6b35",
                  borderRadius: 12, padding: "14px",
                  fontFamily: "var(--sans)", fontWeight: 800, fontSize: 15,
                  cursor: "pointer", transition: "all 0.2s"
                }}>
                  ↓ Download recovered.txt
                </button>
              </div>
            )}
          </div>
        )}

        {/* Footer info */}
        <div style={{
          marginTop: 60, borderTop: "1px solid #1e1e2e", paddingTop: 32,
          display: "flex", gap: 16, flexWrap: "wrap", justifyContent: "center"
        }}>
          {[
            ["Min-Heap", "Priority queue for tree construction"],
            ["Binary Tree", "Huffman tree structure"],
            ["Greedy Algorithm", "Always merges two lowest-freq nodes"],
            ["HashMap", "Character frequency storage"],
            ["Bit Manipulation", "Packs codes into bytes"],
          ].map(([title, desc]) => (
            <div key={title} style={{
              background: "#12121a", border: "1px solid #1e1e2e",
              borderRadius: 10, padding: "14px 18px", minWidth: 160
            }}>
              <div style={{ fontWeight: 700, fontSize: 13, marginBottom: 4, color: "#00ff88" }}>{title}</div>
              <div style={{ fontSize: 12, color: "#666680" }}>{desc}</div>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}