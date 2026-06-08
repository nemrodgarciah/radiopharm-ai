const API_BASE = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000/api/v1";

async function request<T>(path: string, options?: RequestInit): Promise<T> {
  const res = await fetch(`${API_BASE}${path}`, {
    headers: { "Content-Type": "application/json", ...options?.headers },
    ...options,
  });
  if (!res.ok) throw new Error(`API error: ${res.status}`);
  return res.json();
}

export const api = {
  health: () => request<{ status: string }>("/health"),

  // Auth
  register: (body: { email: string; password: string; name: string }) =>
    request<{ access_token: string }>("/auth/register", { method: "POST", body: JSON.stringify(body) }),

  login: (body: { email: string; password: string }) =>
    request<{ access_token: string }>("/auth/login", { method: "POST", body: JSON.stringify(body) }),

  // Literature
  ingestPaper: (url: string) =>
    request("/literature/ingest", { method: "POST", body: JSON.stringify({ url }) }),

  searchLiterature: (q: string, page = 1) =>
    request(`/literature/search?q=${encodeURIComponent(q)}&page=${page}`),

  // Targets
  listTargets: (q = "", page = 1) =>
    request(`/targets?q=${encodeURIComponent(q)}&page=${page}`),

  getTarget: (id: string) => request(`/targets/${id}`),

  getTargetMatches: (id: string) => request(`/targets/${id}/matches`),

  // Chelators
  listChelators: (isotope = "") => request(`/chelators?isotope=${encodeURIComponent(isotope)}`),

  generateChelator: (isotope: string, constraints = {}) =>
    request("/chelators/generate", { method: "POST", body: JSON.stringify({ isotope, constraints }) }),

  // Repurposing
  repurposeSearch: (smiles: string) =>
    request("/repurpose/search", { method: "POST", body: JSON.stringify({ smiles }) }),

  // Synthesis
  planSynthesis: (smiles: string) =>
    request("/synthesize/plan", { method: "POST", body: JSON.stringify({ smiles }) }),

  // Workflows
  createWorkflow: (targetId: string) =>
    request("/workflows", { method: "POST", body: JSON.stringify({ target_id: targetId }) }),

  getWorkflow: (id: string) => request(`/workflows/${id}`),

  advanceWorkflow: (id: string, action: string) =>
    request(`/workflows/${id}/step`, { method: "POST", body: JSON.stringify({ action }) }),

  // Blueprints
  createBlueprint: (workflowId: string) =>
    request("/blueprints", { method: "POST", body: JSON.stringify({ workflow_id: workflowId }) }),

  getBlueprint: (id: string) => request(`/blueprints/${id}`),
};
