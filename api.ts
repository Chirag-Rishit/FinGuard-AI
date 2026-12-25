
import { Injectable, inject } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';

export interface DashboardSummary {
  total_transactions: number;
  high_risk_transactions: number;
  review_transactions: number;
  low_risk_transactions: number;
  pending_alerts: number;
}

export interface Transaction {
  transaction_id: number;
  transaction_time: number;
  amount: number;
  fraud_score: number;
  risk_level: string;
  recommendation: string;
  created_at: string;
}

export interface FraudAlert {
  alert_id: number;
  transaction_id: number;
  status: string;
  notes: string | null;
  reviewed_by: string | null;
  created_at: string;
}

@Injectable({
  providedIn: 'root'
})
export class Api {

  private http = inject(HttpClient);

  private baseUrl = 'http://127.0.0.1:8000/api/v1';

  getDashboardSummary(): Observable<DashboardSummary> {
    return this.http.get<DashboardSummary>(
      `${this.baseUrl}/dashboard/summary`
    );
  }

  getTransactions(): Observable<Transaction[]> {
    return this.http.get<Transaction[]>(
      `${this.baseUrl}/transactions`
    );
  }

  getAlerts(): Observable<FraudAlert[]> {
    return this.http.get<FraudAlert[]>(
      `${this.baseUrl}/alerts`
    );
  }
}
