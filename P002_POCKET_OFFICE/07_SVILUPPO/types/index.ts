export type Priorita = 'alta' | 'media' | 'bassa'

export interface Appuntamento {
  id: string
  user_id: string
  titolo: string
  descrizione?: string
  inizio: string
  fine?: string
  luogo?: string
  contatto_id?: string
  created_at: string
}

export interface Task {
  id: string
  user_id: string
  titolo: string
  note?: string
  priorita: Priorita
  scadenza?: string
  completato: boolean
  completato_il?: string
  created_at: string
}

export interface Contatto {
  id: string
  user_id: string
  nome: string
  azienda?: string
  email?: string
  telefono?: string
  note?: string
  created_at: string
}

export interface FileMeta {
  id: string
  user_id: string
  nome: string
  dimensione: number
  tipo_mime: string
  percorso: string
  cartella: string
  created_at: string
}
