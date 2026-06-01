'use client'

import { useState, useEffect, useCallback } from 'react'
import { createClient } from '@/lib/supabase/client'
import { format, parseISO } from 'date-fns'
import { it } from 'date-fns/locale'
import { Plus, X, Loader2, Trash2, Calendar } from 'lucide-react'
import type { Task, Priorita } from '@/types'

const PRIORITA: Priorita[] = ['alta', 'media', 'bassa']
const PRIORITA_STYLE = {
  alta: 'bg-red-100 text-red-700 border-red-200',
  media: 'bg-amber-100 text-amber-700 border-amber-200',
  bassa: 'bg-slate-100 text-slate-600 border-slate-200',
}

export default function TaskPage() {
  const supabase = createClient()
  const [tasks, setTasks] = useState<Task[]>([])
  const [loading, setLoading] = useState(true)
  const [modalAperto, setModalAperto] = useState(false)
  const [saving, setSaving] = useState(false)
  const [filtro, setFiltro] = useState<'tutti' | 'aperti' | 'completati'>('aperti')
  const [form, setForm] = useState({ titolo: '', note: '', priorita: 'media' as Priorita, scadenza: '' })

  const caricaTasks = useCallback(async () => {
    setLoading(true)
    const { data } = await supabase
      .from('tasks')
      .select('*')
      .order('created_at', { ascending: false })
    setTasks(data ?? [])
    setLoading(false)
  }, [supabase])

  useEffect(() => { caricaTasks() }, [caricaTasks])

  const tasksFiltrati = tasks.filter(t => {
    if (filtro === 'aperti') return !t.completato
    if (filtro === 'completati') return t.completato
    return true
  })

  async function toggleTask(task: Task) {
    await supabase.from('tasks').update({
      completato: !task.completato,
      completato_il: !task.completato ? new Date().toISOString() : null,
    }).eq('id', task.id)
    caricaTasks()
  }

  async function eliminaTask(id: string) {
    await supabase.from('tasks').delete().eq('id', id)
    caricaTasks()
  }

  async function salvaTask() {
    if (!form.titolo) return
    setSaving(true)
    const { data: { user } } = await supabase.auth.getUser()
    await supabase.from('tasks').insert({
      user_id: user!.id,
      titolo: form.titolo,
      note: form.note || null,
      priorita: form.priorita,
      scadenza: form.scadenza || null,
      completato: false,
    })
    setForm({ titolo: '', note: '', priorita: 'media', scadenza: '' })
    setModalAperto(false)
    setSaving(false)
    caricaTasks()
  }

  return (
    <div className="p-4 md:p-8">
      <div className="flex items-center justify-between mb-6">
        <h1 className="text-xl font-bold text-slate-900">Task</h1>
        <button
          onClick={() => setModalAperto(true)}
          className="flex items-center gap-2 px-4 py-2 bg-blue-600 hover:bg-blue-700 text-white text-sm font-medium rounded-xl"
        >
          <Plus className="w-4 h-4" />
          Nuovo
        </button>
      </div>

      {/* Filtri */}
      <div className="flex gap-2 mb-4">
        {(['aperti', 'tutti', 'completati'] as const).map(f => (
          <button
            key={f}
            onClick={() => setFiltro(f)}
            className={`px-3 py-1.5 rounded-lg text-sm font-medium transition-colors capitalize ${
              filtro === f ? 'bg-blue-600 text-white' : 'bg-white border border-slate-200 text-slate-600 hover:bg-slate-50'
            }`}
          >
            {f}
          </button>
        ))}
      </div>

      {/* Lista */}
      <div className="bg-white rounded-2xl border border-slate-200 overflow-hidden">
        {loading ? (
          <div className="flex justify-center py-12">
            <Loader2 className="w-5 h-5 animate-spin text-slate-400" />
          </div>
        ) : tasksFiltrati.length === 0 ? (
          <p className="text-center text-slate-400 text-sm py-12">
            {filtro === 'aperti' ? 'Nessun task aperto' : 'Nessun task'}
          </p>
        ) : (
          <ul>
            {tasksFiltrati.map((task, i) => (
              <li
                key={task.id}
                className={`flex items-start gap-3 px-4 py-3.5 group hover:bg-slate-50 transition-colors ${
                  i > 0 ? 'border-t border-slate-100' : ''
                }`}
              >
                <button
                  onClick={() => toggleTask(task)}
                  className={`mt-0.5 w-5 h-5 rounded-full border-2 shrink-0 flex items-center justify-center transition-colors ${
                    task.completato
                      ? 'bg-emerald-500 border-emerald-500'
                      : 'border-slate-300 hover:border-blue-500'
                  }`}
                >
                  {task.completato && (
                    <svg className="w-2.5 h-2.5 text-white" fill="none" viewBox="0 0 24 24" stroke="currentColor" strokeWidth={3}>
                      <path strokeLinecap="round" strokeLinejoin="round" d="M5 13l4 4L19 7" />
                    </svg>
                  )}
                </button>

                <div className="flex-1 min-w-0">
                  <p className={`text-sm font-medium ${task.completato ? 'line-through text-slate-400' : 'text-slate-800'}`}>
                    {task.titolo}
                  </p>
                  {task.note && <p className="text-xs text-slate-500 mt-0.5">{task.note}</p>}
                  <div className="flex items-center gap-2 mt-1.5">
                    <span className={`text-xs font-medium px-2 py-0.5 rounded-full border ${PRIORITA_STYLE[task.priorita]}`}>
                      {task.priorita}
                    </span>
                    {task.scadenza && (
                      <span className="flex items-center gap-1 text-xs text-slate-400">
                        <Calendar className="w-3 h-3" />
                        {format(parseISO(task.scadenza), 'd MMM', { locale: it })}
                      </span>
                    )}
                  </div>
                </div>

                <button
                  onClick={() => eliminaTask(task.id)}
                  className="opacity-0 group-hover:opacity-100 text-slate-300 hover:text-red-500 transition-all mt-0.5"
                >
                  <Trash2 className="w-4 h-4" />
                </button>
              </li>
            ))}
          </ul>
        )}
      </div>

      {/* Modal */}
      {modalAperto && (
        <div className="fixed inset-0 bg-black/40 z-50 flex items-end md:items-center justify-center p-4">
          <div className="bg-white rounded-2xl w-full max-w-md p-5 shadow-xl">
            <div className="flex items-center justify-between mb-4">
              <h3 className="font-semibold text-slate-900">Nuovo Task</h3>
              <button onClick={() => setModalAperto(false)}>
                <X className="w-5 h-5 text-slate-400" />
              </button>
            </div>

            <div className="space-y-3">
              <input
                type="text"
                placeholder="Titolo *"
                value={form.titolo}
                onChange={e => setForm(f => ({ ...f, titolo: e.target.value }))}
                className="w-full px-3.5 py-2.5 rounded-xl border border-slate-200 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500"
                autoFocus
              />
              <textarea placeholder="Note"
                value={form.note}
                onChange={e => setForm(f => ({ ...f, note: e.target.value }))}
                rows={2}
                className="w-full px-3.5 py-2.5 rounded-xl border border-slate-200 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500 resize-none"
              />
              <div className="grid grid-cols-2 gap-2">
                <div>
                  <label className="text-xs text-slate-500 mb-1 block">Priorita</label>
                  <select
                    value={form.priorita}
                    onChange={e => setForm(f => ({ ...f, priorita: e.target.value as Priorita }))}
                    className="w-full px-3 py-2.5 rounded-xl border border-slate-200 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500 bg-white"
                  >
                    {PRIORITA.map(p => <option key={p} value={p}>{p}</option>)}
                  </select>
                </div>
                <div>
                  <label className="text-xs text-slate-500 mb-1 block">Scadenza</label>
                  <input type="date" value={form.scadenza}
                    onChange={e => setForm(f => ({ ...f, scadenza: e.target.value }))}
                    className="w-full px-3 py-2.5 rounded-xl border border-slate-200 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500"
                  />
                </div>
              </div>
            </div>

            <div className="flex gap-2 mt-4">
              <button onClick={() => setModalAperto(false)}
                className="flex-1 py-2.5 rounded-xl border border-slate-200 text-sm font-medium text-slate-600 hover:bg-slate-50">
                Annulla
              </button>
              <button onClick={salvaTask} disabled={saving || !form.titolo}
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
