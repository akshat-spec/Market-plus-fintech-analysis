import React, { useEffect, useState } from 'react';
import { ArrowUpRight, ArrowDownRight, RefreshCw } from 'lucide-react';

interface MetricCardProps {
  title: string;
  value: string | number;
  trend?: number;
  icon: React.ReactNode;
  loading?: boolean;
}

const MetricCard: React.FC<MetricCardProps> = ({ title, value, trend, icon, loading }) => {
  return (
    <div className="glass-card">
      <div className="flex justify-between items-center mb-4">
        <div className="p-2 bg-indigo-500/10 rounded-lg text-indigo-400">
          {icon}
        </div>
        {loading && <RefreshCw size={16} className="animate-spin text-muted" />}
      </div>
      
      <div>
        <p className="text-muted text-sm font-medium">{title}</p>
        <div className="flex items-end gap-2 mt-1">
          <h3 className="text-2xl font-bold">{value}</h3>
          {trend !== undefined && (
            <span className={`text-xs flex items-center mb-1 ${trend >= 0 ? 'text-success' : 'text-danger'}`}>
              {trend >= 0 ? <ArrowUpRight size={14} /> : <ArrowDownRight size={14} />}
              {Math.abs(trend)}%
            </span>
          )}
        </div>
      </div>
    </div>
  );
};

export default MetricCard;
