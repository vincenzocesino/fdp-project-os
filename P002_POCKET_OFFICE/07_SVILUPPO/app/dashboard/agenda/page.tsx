'use client'

import { useState, useEffect, useCallback } from 'react'
import { createClient } from '@/lib/supabase/client'
import {
  format, startOfMonth, endOfMonth, eachDayOfInterval,
  isSameDay, isSameMonth, parseISO, addMonths, subMonths
} from 'date-fns'
import { it } from 'date-fns/locale'
import { ChevronLeft, ChevronRight, Plus, X, Clock, MapPin, Loader2, Trash2 } from 'lucide-react'
import type { Appuntamento } from '@/types'

export default function AgendaPage() {
  const supabase = createClient()

  const [meseCorrente, setMeseCorrente] = useState(new Date())
  const [appuntamenti, setAppuntamenti] = useState<Appuntamento[]>([])
  const [giornoSelezionato, setGiornoSelezionato] = useState<Date>(new Date())
  const [modalAperto, setModalAperto] = useState(false)
  const [loading, setLoading] = useState(true)
  const [saving, setSaving] = useState(false)
  const [form, setForm] = useState({ titolo: '', inizio: '', fine: '', luogo: '', descrizione: '' })

  const caricaAppuntamenti = useCallback(async () => {
    setLoading(true)
    const inizio = startOfMonth(meseCorrente).toISOString()
    const fine = endOfMonth(meseCorrente).toISOString()
    const { data } = await supabase
      .from('appointments')
      .select('*')
      .gte('inizio', inizio)
      .lte('inizio', fine)
      .order('inizio')
    setAppuntamenti(data ?? [])
    setLoading(false)
  }, [meseCorrente, supabase])

  useEffect(() => { caricaAppuntamenti() }, [caricaAppuntamenti])

  const giorni = eachDayOfInterval({ start: startOfMonth(meseCorrente), end: endOfMonth(meseCorrente) })
  const inizioSettimana = startOfMonth(meseCorrente).getDay()
  const prefissoGiorni = (inizioSettimana + 6) % 7

  const appOggi = appuntamenti.filter(a => isSameDay(parseISO(a.inizio), giornoSelezionato))

  async function salvaAppuntamento() {
    if (!form.titolo || !form.inizio) return
    setSaving(true)
    const { data: { user } } = await supabase.auth.getUser()
    await supabase.from('appointments').insert({
      user_id: user!.id,
      titolo: form.titolo,
      inizio: form.inizio,
      fine: form.fine || null,
      luogo: form.luogo || null,
      descrizione: form.descrizione || null,
    })
    setForm({ titolo: '', inizio: '', fine: '', luogo: '', descrizione: '' })
    setModalAperto(false)
    setSaving(false)
    caricaAppuntamenti()
  }

  async function eliminaAppuntamento(id: string) {
    await supabase.from('appointments').delete().eq('id', id)
    caricaAppuntamenti()
  }

  const GIORNI_SETT = ['Lun', 'Mar', 'Mer', 'Gio', 'Ven', 'Sab', 'Dom']

  return (
    <div className="p-4 md:p-8">
      <div className="flex items-center justify-between mb-6">
        <h1 className="text-xl font-bold text-slate-900">Agenda</h1>
        <button
          onClick={() => setModalAperto(true)}
          className="flex items-center gap-2 px-4 py-2 bg-blue-600 hover:bg-blue-700 text-white text-sm font-medium rounded-xl transition-colors"
        >
          <Plus className="w-4 h-4" />
          Nuovo
        </button>
      </div>

      <div className="grid md:grid-cols-[1fr_320px] gap-4">
        {/* Calendario */}
        <div className="bg-white rounded-2xl border border-slate-200 p-4">
          <div className="flex items-center justify-between mb-4">
            <button onClick={() => setMeseCorrente(m => subMonths(m, 1))} className="p-1.5 hover:bg-slate-100 rounded-lg">
              <ChevronLeft className="w-4 h-4 text-slate-600" />
            </button>
            <h2 className="font-semibold text-slate-800 capitalize">
              {format(meseCorrente, 'MMMM yyyy', { locale: it })}
            </h2>
            <button onClick={() => setMeseCorrente(m => addMonths(m, 1))} className="p-1.5 hover:bg-slate-100 rounded-lg">
              <ChevronRight className="w-4 h-4 text-slate-600" />
            </button>
          </div>

          <div className="grid grid-cols-7 gap-px">
            {GIORNI_SETT.map(g => (
              <div key={g} className="text-center text-xs font-medium text-slate-400 py-2">{g}</div>
            ))}
            {Array.from({ length: prefissoGiorni }).map((_, i) => <div key={`p${i}`} />)}
            {giorni.map(giorno => {
              const haApp = appuntamenti.some(a => isSameDay(parseISO(a.inizio), giorno))
              const selezionato = isSameDay(giorno, giornoSelezionato)
              const isOggi = isSameDay(giorno, new Date())
              return (
                <button
                  key={giorno.toISOString()}
                  onClick={() => setGiornoSelezionato(giorno)}
                  className={`relative aspect-square flex flex-col items-center justify-center rounded-xl text-sm font-medium transition-colors ${
                    selezionato ? 'bg-blue-600 text-white' :
                    isOggi ? 'bg-blue-50 text-blue-700' :
                    'hover:bg-slate-50 text-slate-700'
                  }`}
                >
                  {format(giorno, 'd')}
                  {haApp && !selezionato && (
                    <span className="absolute bottom-1 w-1 h-1 rounded-full bg-blue-500" />
                  )}
                </button>
              )
            })}
          </div>
        </div>

        {/* Dettaglio giorno */}
        <div className="bg-white rounded-2xl border border-slate-200 p-4">
          <h3 className="font-semibold text-slate-800 mb-3 capitalize text-sm">
            {format(giornoSelezionato, "EEEE d MMMM", { locale: it })}
          </h3>
          {loading ? (
            <div className="flex justify-center py-8">
              <Loader2 className="w-5 h-5 animate-spin text-slate-400" />
            </div>
          ) : appOggi.length === 0 ? (
            <p className="text-sm text-slate-400 text-center py-8">Nessun appuntamento</p>
          ) : (
            <div className="space-y-2">
              {appOggi.map(a => (
                <div key={a.id} className="bg-slate-50 rounded-xl p-3 group">
                  <div className="flex items-start justify-between gap-2">
                    <p className="text-sm font-medium text-slate-800">{a.titolo}</p>
                    <button
                      onClick={() => eliminaAppuntamento(a.id)}
                      className="opacity-0 group-hover:opacity-100 text-slate-400 hover:text-red-500 transition-all"
                    >
                      <Trash2 className="w-3.5 h-3.5" />
                    </button>
                  </div>
                  <div className="flex items-center gap-3 mt-1">
                    <span className="flex items-center gap-1 text-xs text-slate-500">
                      <Clock className="w-3 h-3" />
                      {format(parseISO(a.inizio), 'HH:mm')}
                      {a.fine && ` → ${format(parseISO(a.fine), 'HH:mm')}`}
                    </span>
                    {a.luogo && (
                      <span className="flex items-center gap-1 text-xs text-slate-500">
                        <MapPin className="w-3 h-3" />
                        {a.luogo}
                      </span>
                    )}
                  </div>
                  {a.descrizione && <p className="text-xs text-slate-500 mt-1">{a.descrizione}</p>}
                </div>
              ))}
            </div>
          )}
        </div>
      </div>

      {/* Modal nuovo appuntamento */}
      {modalAperto && (
        <div className="fixed inset-0 bg-black/40 z-50 flex items-end md:items-center justify-center p-4">
          <div className="bg-white rounded-2xl w-full max-w-md p-5 shadow-xl">
            <div className="flex items-center justify-between mb-4">
              <h3 className="font-semibold text-slate-900">Nuovo Appuntamento</h3>
              <button onClick={() => setModalAperto(false)} className="text-slate-400 hover:text-slate-600">
                <X className="w-5 h-5" />
              </button>
            </div>

            <div className="space-y-3">
              <input
                type="text"
                placeholder="Titolo *"
                value={form.titolo}
                onChange={e => setForm(f => ({ ...f, titolo: e.target.value }))}
                className="w-full px-3.5 py-2.5 rounded-xl border border-slate-200 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500"
              />
              <div className="grid grid-cols-2 gap-2">
                <div>
                  <label className="text-xs text-slate-500 mb-1 block">Inizio *</label>
                  <input type="datetime-local" value={form.inizio}
                    onChange={e => setForm(f => ({ ...f, inizio: e.target.value }))}
                    className="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500"
                  />
                </div>
                <div>
                  <label className="text-xs text-slate-500 mb-1 block">Fine</label>
                  <input type="datetime-local" value={form.fine}
                    onChange={e => setForm(f => ({ ...f, fine: e.target.value }))}
                    className="w-full px-3 py-2 rounded-xl border border-slate-200 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500"
                  />
                </div>
              </div>
              <input type="text" placeholder="Luogo"
                value={form.luogo}
                onChange={e => setForm(f => ({ ...f, luogo: e.target.value }))}
                className="w-full px-3.5 py-2.5 rounded-xl border border-slate-200 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500"
              />
              <textarea placeholder="Note"
                value={form.descrizione}
                onChange={e => setForm(f => ({ ...f, descrizione: e.target.value }))}
                rows={2}
                className="w-full px-3.5 py-2.5 rounded-xl border border-slate-200 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500 resize-none"
              />
            </div>

            <div className="flex gap-2 mt-4">
              <button onClick={() => setModalAperto(false)}
                className="flex-1 py-2.5 rounded-xl border border-slate-200 text-sm font-medium text-slate-600 hover:bg-slate-50">
                Annulla
              </button>
              <button onClick={salvaAppuntamento} disabled={saving || !form.titolo || !form.inizio}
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
