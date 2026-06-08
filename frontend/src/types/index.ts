export interface Target {
  id: string;
  name: string;
  gene_symbol?: string;
  protein_class?: string;
  description?: string;
  uniprot_id?: string;
  cancer_types: string[];
  created_at: string;
}

export interface TheranosticPair {
  id: string;
  target_id: string;
  diagnostic_isotope: string;
  therapeutic_isotope: string;
  chelator?: string;
  linker_strategy?: string;
  clinical_trial_phase?: string;
  evidence_score: number;
  known_agents: string[];
}

export interface Chelator {
  id: string;
  name: string;
  smiles: string;
  mol_formula?: string;
  donor_atoms?: number;
  denticity?: number;
  compatible_isotopes: string[];
  log_p?: number;
  mw?: number;
  synthetic_accessibility_score?: number;
}

export interface LiteratureEntry {
  id: string;
  title: string;
  authors: string[];
  journal?: string;
  year?: number;
  doi?: string;
  url?: string;
  abstract?: string;
  tags: string[];
  created_at: string;
}

export interface Workflow {
  id: string;
  status: string;
  target_id?: string;
  created_at: string;
  updated_at?: string;
}

export interface Blueprint {
  id: string;
  workflow_id: string;
  is_published: boolean;
  created_at: string;
  report_pdf_url?: string;
}
