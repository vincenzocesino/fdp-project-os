import { createClient } from '@/lib/supabase/server'
import { format, isToday, parseISO } from 'date-fns'
import { it } from 'date-fns/locale'
import { CalendarDays, CheckSquare, FolderOpen, BookUser, Clock } from 'lucide-react'
import Link from 'next/link'

export default async function DashboardPage() {
  const supabase = await createClient()
  const { data: { user } } = await supabase.auth.getUser()

  const oggi = new Date().toISOString().split('T')[0]

  const [{ data: appuntamenti }, { data: tasks }, { data: file }, { data: contatti }] =
    await Promise.all([
      supabase
        .from('appointments')
        .select('*')
        .eq('user_id', user!.id)
        .gte('inizio', oggi + 'T00:00:00')
        .lte('inizio', oggi + 'T23:59:59')
        .order('inizio'),
      supabase
        .from('tasks')
        .select('*')
        .eq('user_id', user!.id)
        .eq('completato', false)
        .order('created_at', { ascending: false }),
      supabase
        .from('files')
        .select('*')
        .eq('user_id', user!.id)
        .order('created_at', { ascending: false })
        .limit(4),
      supabase
        .from('contacts')
        .select('count')
        .eq('user_id', user!.id),
    ])

  const dataOggi = format(new Date(), "EEEE d MMMM yyyy", { locale: it })
  const pendingTasks = tasks?.length ?? 0
  const totaleFile = file?.length ?? 0
  const totaleContatti = (contatti as unknown as { count: number }[])?.[0]?.count ?? 0

  return (
    <div className="p-4 md:p-8 max-w-4xl">
      <div className="mb-6">
        <h1 className="text-xl font-bold text-slate-900 capitalize">{dataOggi}</h1>
        <p className="text-slate-500 text-sm mt-0.5">Bentornato nel tuo ufficio</p>
      </div>

      {/* Cards riassuntive */}
      <div className="grid grid-cols-2 md:grid-cols-4 gap-3 mb-8">
        <StatCard
          href="/dashboard/agenda"
          icon={<CalendarDays className="w-5 h-5 text-blue-600" />}
          label="Oggi"
          value={appuntamenti?.length ?? 0}
          unit="appuntamento"
          bg="bg-blue-50"
        />
        <StatCard
          href="/dashboard/task"
          icon={<CheckSquare className="w-5 h-5 text-emerald-600" />}
          label="Task aperti"
          value={pendingTasks}
          unit="pendente"
          bg="bg-emerald-50"
        />
        <StatCard
          href="/dashboard/vault"
          icon={<FolderOpen className="w-5 h-5 text-amber-600" />}
          label="File recenti"
          value={totaleFile}
          unit="file"
          bg="bg-amber-50"
        />
        <StatCard
          href="/dashboard/rubrica"
          icon={<BookUser className="w-5 h-5 text-purple-600" />}
          label="Contatti"
          value={totaleContatti}
          unit="contatto"
          bg="bg-purple-50"
        />
      </div>

      {/* Appuntamenti oggi */}
      <Section title="Appuntamenti di oggi" href="/dashboard/agenda" emptyMsg="Nessun appuntamento oggi">
        {appuntamenti?.map(a => (
          <div key={a.id} className="flex items-start gap-3 py-3 border-b border-slate-100 last:border-0">
            <div className="flex items-center gap-1 text-blue-600 shrink-0 mt-0.5">
              <Clock className="w-3.5 h-3.5" />
              <span className="text-xs font-medium">
                {format(parseISO(a.inizio), 'HH:mm')}
              </span>
            </div>
            <div>
              <p className="text-sm font-medium text-slate-800">{a.titolo}</p>
              {a.luogo && <p className="text-xs text-slate-500">{a.luogo}</p>}
            </div>
          </div>
        ))}
      </Section>

      {/* Task urgenti */}
      <Section title="Task aperti" href="/dashboard/task" emptyMsg="Nessun task in sospeso">
        {tasks?.slice(0, 5).map(t => (
          <div key={t.id} className="flex items-center gap-3 py-3 border-b border-slate-100 last:border-0">
            <PrioritaBadge priorita={t.priorita} />
            <p className="text-sm text-slate-800 flex-1">{t.titolo}</p>
            {t.scadenza && (
              <span className="text-xs text-slate-400">
                {format(parseISO(t.scadenza), 'd MMM', { locale: it })}
              </span>
            )}
          </div>
        ))}
      </Section>
    </div>
  )
}

function StatCard({ href, icon, label, value, unit, bg }: {
  href: string; icon: React.ReactNode; label: string
  value: number; unit: string; bg: string
}) {
  return (
    <Link href={href} className={`${bg} rounded-2xl p-4 hover:scale-[1.02] transition-transform`}>
      <div className="mb-2">{icon}</div>
      <div className="text-2xl font-bold text-slate-900">{value}</div>
      <div className="text-xs text-slate-500 mt-0.5">{label}</div>
    </Link>
  )
}

function Section({ title, href, emptyMsg, children }: {
  title: string; href: string; emptyMsg: string; children: React.ReactNode
}) {
  const hasChildren = Array.isArray(children) ? children.some(Boolean) : Boolean(children)
  return (
    <div className="mb-6 bg-white rounded-2xl border border-slate-200 overflow-hidden">
      <div className="flex items-center justify-between px-4 py-3 border-b border-slate-100">
        <h2 className="font-semibold text-slate-800 text-sm">{title}</h2>
        <Link href={href} className="text-xs text-blue-600 hover:underline">Vedi tutti</Link>
      </div>
      <div className="px-4">
        {hasChildren ? children : (
          <p className="text-sm text-slate-400 py-4 text-center">{emptyMsg}</p>
        )}
      </div>
    </div>
  )
}

function PrioritaBadge({ priorita }: { priorita: string }) {
  const map = {
    alta: 'bg-red-100 text-red-700',
    media: 'bg-amber-100 text-amber-700',
    bassa: 'bg-slate-100 text-slate-600',
  }
  return (
    <span className={`text-xs font-medium px-2 py-0.5 rounded-full ${map[priorita as keyof typeof map] ?? map.bassa}`}>
      {priorita}
    </span>
  )
}
