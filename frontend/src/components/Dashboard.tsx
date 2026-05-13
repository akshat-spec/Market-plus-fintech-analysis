import React, { useState, useEffect } from 'react';
import axios from 'axios';
import { 
  Users, 
  Activity, 
  BarChart3, 
  TrendingUp, 
  ShieldCheck, 
  Search, 
  Eye, 
  Briefcase,
  HeartPulse
} from 'lucide-react';
import MetricCard from './MetricCard';
import FunnelChart from './FunnelChart';
import { 
  LineChart, 
  Line, 
  XAxis, 
  YAxis, 
  CartesianGrid, 
  Tooltip, 
  ResponsiveContainer, 
  AreaChart, 
  Area 
} from 'recharts';

const Dashboard: React.FC = () => {
  const [loading, setLoading] = useState(true);
  const [kpiData, setKpiData] = useState<any>(null);
  const [funnelData, setFunnelData] = useState<any>([]);
  const [trends, setTrends] = useState<any>([]);
  const [health, setHealth] = useState<any>(null);

  const fetchData = async () => {
    setLoading(true);
    try {
      const [kpiRes, funnelRes, trendsRes, healthRes] = await Promise.all([
        axios.get('http://localhost:5000/api/kpi/summary'),
        axios.get('http://localhost:5000/api/metrics/funnel'),
        axios.get('http://localhost:5000/api/kpi/trends'),
        axios.get('http://localhost:5000/api/health')
      ]);

      setKpiData(kpiRes.data.data);
      setFunnelData(funnelRes.data.data);
      setTrends(trendsRes.data.data);
      setHealth(healthRes.data.data);
    } catch (error) {
      console.error("Error fetching dashboard data", error);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchData();
    const interval = setInterval(fetchData, 30000); // 30s auto-refresh
    return () => clearInterval(interval);
  }, []);

  return (
    <div className="container">
      <header className="flex justify-between items-center mb-8">
        <div>
          <h1>MarketPulse <span className="text-lg text-muted">Fintech Analytics</span></h1>
          <div className="flex items-center gap-2">
            <span className={`badge ${health?.status === 'healthy' ? 'badge-success' : 'badge-warning'}`}>
              <HeartPulse size={12} className="inline mr-1" />
              Pipeline: {health?.pipeline || 'Offline'}
            </span>
            <span className="text-xs text-muted">Auto-refreshes every 30s</span>
          </div>
        </div>
        <div className="text-right">
          <p className="text-sm text-muted">Last updated: {new Date().toLocaleTimeString()}</p>
        </div>
      </header>

      <div className="grid-cols-4">
        <MetricCard 
          title="Daily Active Users" 
          value={kpiData?.dau || '0'} 
          trend={12.5} 
          icon={<Users size={20} />} 
          loading={loading}
        />
        <MetricCard 
          title="Total Trades" 
          value={kpiData?.total_trades || '0'} 
          trend={8.2} 
          icon={<TrendingUp size={20} />} 
          loading={loading}
        />
        <MetricCard 
          title="Conversion Rate" 
          value={kpiData?.conversion_rate || '0%'} 
          trend={2.4} 
          icon={<Activity size={20} />} 
          loading={loading}
        />
        <MetricCard 
          title="Total Users" 
          value={kpiData?.total_users || '0'} 
          icon={<ShieldCheck size={20} />} 
          loading={loading}
        />
      </div>

      <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '1.5rem', marginBottom: '1.5rem' }}>
        <div className="glass-card">
          <h3 className="text-lg font-bold mb-6">User Activity Trends</h3>
          <div style={{ height: '320px' }}>
            <ResponsiveContainer width="100%" height="100%">
              <AreaChart data={trends}>
                <defs>
                  <linearGradient id="colorCount" x1="0" y1="0" x2="0" y2="1">
                    <stop offset="5%" stopColor="#6366f1" stopOpacity={0.3}/>
                    <stop offset="95%" stopColor="#6366f1" stopOpacity={0}/>
                  </linearGradient>
                </defs>
                <CartesianGrid strokeDasharray="3 3" stroke="rgba(255,255,255,0.05)" />
                <XAxis dataKey="date" tick={{ fill: '#94a3b8', fontSize: 10 }} axisLine={false} />
                <YAxis tick={{ fill: '#94a3b8', fontSize: 10 }} axisLine={false} />
                <Tooltip 
                  contentStyle={{ backgroundColor: '#1e293b', border: '1px solid rgba(255,255,255,0.1)', borderRadius: '8px' }}
                />
                <Area type="monotone" dataKey="count" stroke="#6366f1" fillOpacity={1} fill="url(#colorCount)" />
              </AreaChart>
            </ResponsiveContainer>
          </div>
        </div>
        
        <FunnelChart data={funnelData} />
      </div>

      <div className="glass-card">
        <h3 className="text-lg font-bold mb-4">Step Churn Breakdown</h3>
        <table style={{ width: '100%', borderCollapse: 'collapse' }}>
          <thead>
            <tr style={{ borderBottom: '1px solid var(--border)', textAlign: 'left' }}>
              <th className="py-4 text-muted font-medium">Stage</th>
              <th className="py-4 text-muted font-medium">Icon</th>
              <th className="py-4 text-muted font-medium">Unique Users</th>
              <th className="py-4 text-muted font-medium">Drop-off Rate</th>
              <th className="py-4 text-muted font-medium">Status</th>
            </tr>
          </thead>
          <tbody>
            {funnelData.map((step: any, idx: number) => (
              <tr key={idx} style={{ borderBottom: '1px solid var(--border)' }}>
                <td className="py-4 font-medium capitalize">{step.step.replace('_', ' ')}</td>
                <td className="py-4">
                  {step.step === 'registration' && <Users size={16} />}
                  {step.step === 'kyc' && <ShieldCheck size={16} />}
                  {step.step === 'ipo_screener' && <Search size={16} />}
                  {step.step === 'watchlist' && <Eye size={16} />}
                  {step.step === 'trade' && <Briefcase size={16} />}
                </td>
                <td className="py-4">{step.count.toLocaleString()}</td>
                <td className="py-4">
                  {step.drop_off > 0 ? (
                    <span className="text-danger font-bold">{step.drop_off}%</span>
                  ) : (
                    <span className="text-muted">N/A</span>
                  )}
                </td>
                <td className="py-4">
                    <div className="w-24 h-1.5 bg-slate-700 rounded-full overflow-hidden">
                        <div 
                            className="h-full bg-indigo-500" 
                            style={{ width: `${(step.count / (funnelData[0]?.count || 1)) * 100}%` }}
                        ></div>
                    </div>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
};

export default Dashboard;
