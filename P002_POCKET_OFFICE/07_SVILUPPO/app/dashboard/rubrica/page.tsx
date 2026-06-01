'use client'

import { useState, useEffect, useCallback } from 'react'
import { createClient } from '@/lib/supabase/client'
import { Plus, X, Loader2, Trash2, Search, Phone, Mail, Building2 } from 'lucide-react'
import type { Contatto } from '@/types'

export default function RubricaPage() {
  const supabase = createClient()
  const [contatti, setContatti] = useState<Contatto[]>([])
  const [loading, setLoading] = useState(true)
  const [cerca, setCerca] = useState('')
  const [modalAperto, setModalAperto] = useState(false)
  const [saving, setSaving] = useState(false)
  const [form, setForm] = useState({ nome: '', azienda: '', email: '', telefono: '', note: '' })

  const caricaContatti = useCallback(async () => {
    setLoading(true)
    const { data } = await supabase.from('contacts').select('*').order('nome')
    setContatti(data ?? [])
    setLoading(false)
  }, [supabase])

  useEffect(() => { caricaContatti() }, [caricaContatti])

  const contattiFiltrati = contatti.filter(c =>
    c.nome.toLowerCase().includes(cerca.toLowerCase()) ||
    c.azienda?.toLowerCase().includes(cerca.toLowerCase()) ||
    c.email?.toLowerCase().includes(cerca.toLowerCase())
  )

  async function salvaContatto() {
    if (!form.nome) return
    setSaving(true)
    const { data: { user } } = await supabase.auth.getUser()
    await supabase.from('contacts').insert({
      user_id: user!.id,
      nome: form.nome,
      azienda: form.azienda || null,
      email: form.email || null,
      telefono: form.telefono || null,
      note: form.note || null,
    })
    setForm({ nome: '', azienda: '', email: '', telefono: '', note: '' })
    setModalAperto(false)
    setSaving(false)
    caricaContatti()
  }

  async function eliminaContatto(id: string) {
    if (!confirm('Eliminare questo contatto?')) return
    await supabase.from('contacts').delete().eq('id', id)
    caricaContatti()
  }

  function iniziali(nome: string) {
    return nome.split(' ').map(p => p[0]).join('').toUpperCase().slice(0, 2)
  }

  const COLORI = ['bg-blue-500', 'bg-purple-500', 'bg-emerald-500', 'bg-amber-500', 'bg-rose-500', 'bg-cyan-500']
  function coloreAvatar(nome: string) {
    const i = nome.charCodeAt(0) % COLORI.length
    return COLORI[i]
  }

  return (
    <div className="p-4 md:p-8">
      <div className="flex items-center justify-between mb-6">
        <h1 className="text-xl font-bold text-slate-900">Rubrica</h1>
        <button
          onClick={() => setModalAperto(true)}
          className="flex items-center gap-2 px-4 py-2 bg-blue-600 hover:bg-blue-700 text-white text-sm font-medium rounded-xl"
        >
          <Plus className="w-4 h-4" />
          Nuovo
        </button>
      </div>

      {/* Ricerca */}
      <div className="relative mb-4">
        <Search className="absolute left-3 top-1/2 -translate-y-1/2 w-4 h-4 text-slate-400" />
        <input
          type="text"
          placeholder="Cerca per nome, azienda, email..."
          value={cerca}
          onChange={e => setCerca(e.target.value)}
          className="w-full pl-9 pr-4 py-2.5 rounded-xl border border-slate-200 text-sm bg-white focus:outline-none focus:ring-2 focus:ring-blue-500"
        />
      </div>

      {loading ? (
        <div className="flex justify-center py-12">
          <Loader2 className="w-5 h-5 animate-spin text-slate-400" />
        </div>
      ) : contattiFiltrati.length === 0 ? (
        <p className="text-center text-slate-400 text-sm py-12">
          {cerca ? 'Nessun risultato' : 'Nessun contatto'}
        </p>
      ) : (
        <div className="grid sm:grid-cols-2 lg:grid-cols-3 gap-3">
          {contattiFiltrati.map(c => (
            <div key={c.id} className="bg-white rounded-2xl border border-slate-200 p-4 group hover:shadow-sm transition-shadow">
              <div className="flex items-start justify-between gap-2 mb-3">
                <div className="flex items-center gap-3">
                  <div className={`w-10 h-10 rounded-xl ${coloreAvatar(c.nome)} flex items-center justify-center shrink-0`}>
                    <span className="text-white text-sm font-bold">{iniziali(c.nome)}</span>
                  </div>
                  <div>
                    <p className="font-semibold text-slate-900 text-sm leading-tight">{c.nome}</p>
                    {c.azienda && (
                      <p className="text-xs text-slate-500 flex items-center gap-1 mt-0.5">
                        <Building2 className="w-3 h-3" />
                        {c.azienda}
                      </p>
                    )}
                  </div>
                </div>
                <button
                  onClick={() => eliminaContatto(c.id)}
                  className="opacity-0 group-hover:opacity-100 text-slate-300 hover:text-red-500 transition-all shrink-0"
                >
                  <Trash2 className="w-3.5 h-3.5" />
                </button>
              </div>

              <div className="space-y-1.5">
                {c.telefono && (
                  <a href={`tel:${c.telefono}`} className="flex items-center gap-2 text-xs text-slate-600 hover:text-blue-600 transition-colors">
                    <Phone className="w-3.5 h-3.5 shrink-0 text-slate-400" />
                    {c.telefono}
                  </a>
                )}
                {c.email && (
                  <a href={`mailto:${c.email}`} className="flex items-center gap-2 text-xs text-slate-600 hover:text-blue-600 transition-colors">
                    <Mail className="w-3.5 h-3.5 shrink-0 text-slate-400" />
                    <span className="truncate">{c.email}</span>
                  </a>
                )}
              </div>
              {c.note && <p className="text-xs text-slate-400 mt-2 line-clamp-2">{c.note}</p>}
            </div>
          ))}
        </div>
      )}

      {/* Modal */}
      {modalAperto && (
        <div className="fixed inset-0 bg-black/40 z-50 flex items-end md:items-center justify-center p-4">
          <div className="bg-white rounded-2xl w-full max-w-md p-5 shadow-xl">
            <div className="flex items-center justify-between mb-4">
              <h3 className="font-semibold text-slate-900">Nuovo Contatto</h3>
              <button onClick={() => setModalAperto(false)}>
                <X className="w-5 h-5 text-slate-400" />
              </button>
            </div>

            <div className="space-y-3">
              <input type="text" placeholder="Nome *"
                value={form.nome} onChange={e => setForm(f => ({ ...f, nome: e.target.value }))}
                className="w-full px-3.5 py-2.5 rounded-xl border border-slate-200 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500"
                autoFocus
              />
              <input type="text" placeholder="Azienda"
                value={form.azienda} onChange={e => setForm(f => ({ ...f, azienda: e.target.value }))}
                className="w-full px-3.5 py-2.5 rounded-xl border border-slate-200 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500"
              />
              <div className="grid grid-cols-2 gap-2">
                <input type="tel" placeholder="Telefono"
                  value={form.telefono} onChange={e => setForm(f => ({ ...f, telefono: e.target.value }))}
                  className="w-full px-3.5 py-2.5 rounded-xl border border-slate-200 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500"
                />
                <input type="email" placeholder="Email"
                  value={form.email} onChange={e => setForm(f => ({ ...f, email: e.target.value }))}
                  className="w-full px-3.5 py-2.5 rounded-xl border border-slate-200 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500"
                />
              </div>
              <textarea placeholder="Note"
                value={form.note} onChange={e => setForm(f => ({ ...f, note: e.target.value }))}
                rows={2}
                className="w-full px-3.5 py-2.5 rounded-xl border border-slate-200 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500 resize-none"
              />
            </div>

            <div className="flex gap-2 mt-4">
              <button onClick={() => setModalAperto(false)}
                className="flex-1 py-2.5 rounded-xl border border-slate-200 text-sm font-medium text-slate-600 hover:bg-slate-50">
                Annulla
              </button>
              <button onClick={salvaContatto} disabled={saving || !form.nome}
                className="flex-1 py-2.5 rounded-xl bg-blue-600 hover:bg-blue-700 disabled:opacity-50 text-white text-sm font-medium flex items-center justify-center gap-2">
                {saving && <Loader2 className="w-3.5 h-3.5 animate-spin" />}
                Salva
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  )
}
