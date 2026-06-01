'use client'

import { useState, useEffect, useCallback, useRef } from 'react'
import { createClient } from '@/lib/supabase/client'
import { format, parseISO } from 'date-fns'
import { it } from 'date-fns/locale'
import {
  Upload, Trash2, Download, FileText, Image, Film, Music,
  Archive, File, Loader2, CloudUpload
} from 'lucide-react'
import type { FileMeta } from '@/types'

function iconeFile(mime: string) {
  if (mime.startsWith('image/')) return <Image className="w-6 h-6 text-purple-500" />
  if (mime.startsWith('video/')) return <Film className="w-6 h-6 text-pink-500" />
  if (mime.startsWith('audio/')) return <Music className="w-6 h-6 text-amber-500" />
  if (mime.includes('pdf')) return <FileText className="w-6 h-6 text-red-500" />
  if (mime.includes('zip') || mime.includes('rar')) return <Archive className="w-6 h-6 text-slate-500" />
  return <File className="w-6 h-6 text-blue-500" />
}

function formattaDimensione(bytes: number) {
  if (bytes < 1024) return `${bytes} B`
  if (bytes < 1048576) return `${(bytes / 1024).toFixed(1)} KB`
  return `${(bytes / 1048576).toFixed(1)} MB`
}

export default function VaultPage() {
  const supabase = createClient()
  const [files, setFiles] = useState<FileMeta[]>([])
  const [loading, setLoading] = useState(true)
  const [uploading, setUploading] = useState(false)
  const [dragOver, setDragOver] = useState(false)
  const fileInputRef = useRef<HTMLInputElement>(null)

  const caricaFile = useCallback(async () => {
    setLoading(true)
    const { data } = await supabase.from('files').select('*').order('created_at', { ascending: false })
    setFiles(data ?? [])
    setLoading(false)
  }, [supabase])

  useEffect(() => { caricaFile() }, [caricaFile])

  async function uploadFile(file: File) {
    const { data: { user } } = await supabase.auth.getUser()
    const percorso = `${user!.id}/${Date.now()}_${file.name}`

    const { error } = await supabase.storage.from('vault').upload(percorso, file)
    if (error) { alert('Errore upload: ' + error.message); return }

    await supabase.from('files').insert({
      user_id: user!.id,
      nome: file.name,
      dimensione: file.size,
      tipo_mime: file.type || 'application/octet-stream',
      percorso,
      cartella: '/',
    })
    caricaFile()
  }

  async function handleFiles(fileList: FileList) {
    setUploading(true)
    for (const file of Array.from(fileList)) {
      await uploadFile(file)
    }
    setUploading(false)
  }

  async function scaricaFile(f: FileMeta) {
    const { data } = await supabase.storage.from('vault').download(f.percorso)
    if (!data) return
    const url = URL.createObjectURL(data)
    const a = document.createElement('a')
    a.href = url
    a.download = f.nome
    a.click()
    URL.revokeObjectURL(url)
  }

  async function eliminaFile(f: FileMeta) {
    if (!confirm(`Eliminare "${f.nome}"?`)) return
    await supabase.storage.from('vault').remove([f.percorso])
    await supabase.from('files').delete().eq('id', f.id)
    caricaFile()
  }

  return (
    <div className="p-4 md:p-8">
      <div className="flex items-center justify-between mb-6">
        <h1 className="text-xl font-bold text-slate-900">File Vault</h1>
        <button
          onClick={() => fileInputRef.current?.click()}
          className="flex items-center gap-2 px-4 py-2 bg-blue-600 hover:bg-blue-700 text-white text-sm font-medium rounded-xl"
        >
          <Upload className="w-4 h-4" />
          Carica
        </button>
        <input
          ref={fileInputRef}
          type="file"
          multiple
          className="hidden"
          onChange={e => e.target.files && handleFiles(e.target.files)}
        />
      </div>

      {/* Drop zone */}
      <div
        onDragOver={e => { e.preventDefault(); setDragOver(true) }}
        onDragLeave={() => setDragOver(false)}
        onDrop={e => {
          e.preventDefault()
          setDragOver(false)
          e.dataTransfer.files && handleFiles(e.dataTransfer.files)
        }}
        onClick={() => fileInputRef.current?.click()}
        className={`border-2 border-dashed rounded-2xl p-8 mb-6 text-center cursor-pointer transition-colors ${
          dragOver ? 'border-blue-400 bg-blue-50' : 'border-slate-200 hover:border-blue-300 hover:bg-slate-50'
        }`}
      >
        {uploading ? (
          <div className="flex flex-col items-center gap-2 text-blue-600">
            <Loader2 className="w-8 h-8 animate-spin" />
            <p className="text-sm font-medium">Caricamento in corso...</p>
          </div>
        ) : (
          <div className="flex flex-col items-center gap-2 text-slate-400">
            <CloudUpload className="w-8 h-8" />
            <p className="text-sm font-medium">Trascina file qui o clicca per selezionare</p>
            <p className="text-xs">Tutti i formati supportati</p>
          </div>
        )}
      </div>

      {/* Lista file */}
      {loading ? (
        <div className="flex justify-center py-12">
          <Loader2 className="w-5 h-5 animate-spin text-slate-400" />
        </div>
      ) : files.length === 0 ? (
        <p className="text-center text-slate-400 text-sm py-8">Nessun file caricato</p>
      ) : (
        <div className="bg-white rounded-2xl border border-slate-200 overflow-hidden">
          <ul>
            {files.map((f, i) => (
              <li key={f.id}
                className={`flex items-center gap-3 px-4 py-3.5 group hover:bg-slate-50 ${
                  i > 0 ? 'border-t border-slate-100' : ''
                }`}
              >
                <div className="shrink-0">{iconeFile(f.tipo_mime)}</div>
                <div className="flex-1 min-w-0">
                  <p className="text-sm font-medium text-slate-800 truncate">{f.nome}</p>
                  <p className="text-xs text-slate-400">
                    {formattaDimensione(f.dimensione)} &middot; {format(parseISO(f.created_at), 'd MMM yyyy', { locale: it })}
                  </p>
                </div>
                <div className="flex items-center gap-1 opacity-0 group-hover:opacity-100 transition-opacity">
                  <button
                    onClick={() => scaricaFile(f)}
                    className="p-1.5 text-slate-400 hover:text-blue-600 hover:bg-blue-50 rounded-lg"
                    title="Scarica"
                  >
                    <Download className="w-4 h-4" />
                  </button>
                  <button
                    onClick={() => eliminaFile(f)}
                    className="p-1.5 text-slate-400 hover:text-red-500 hover:bg-red-50 rounded-lg"
                    title="Elimina"
                  >
                    <Trash2 className="w-4 h-4" />
                  </button>
                </div>
              </li>
            ))}
          </ul>
        </div>
      )}
    </div>
  )
}
