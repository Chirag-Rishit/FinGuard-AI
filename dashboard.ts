
import { Component, OnInit, inject } from '@angular/core';
import { Router } from '@angular/router';
import { Api, DashboardSummary, Transaction } from '../../services/api';
import { Auth } from '../../services/auth';

interface DashboardStat {
  title: string;
  value: string;
  change: string;
  icon: string;
  color: string;
}

interface DashboardTransaction {
  id: string;
  name: string;
  category: string;
  amount: string;
  score: string;
  status: string;
  initials: string;
}

@Component({
  selector: 'app-dashboard',
  standalone: true,
  imports: [],
  templateUrl: './dashboard.html',
  styleUrl: './dashboard.css'
})
export class Dashboard implements OnInit {

  private api = inject(Api);
  private auth = inject(Auth);
  private router = inject(Router);

  activeNav = 'Overview';

  loading = true;
  errorMessage = '';

  currentUser = this.auth.getUser();

  userName = this.currentUser?.full_name || 'Fraud Analyst';
  userRole = this.currentUser?.role || 'ANALYST';

  userInitials = this.userName
    .split(' ')
    .map(part => part.charAt(0))
    .join('')
    .substring(0, 2)
    .toUpperCase();

  navItems = [
    { name: 'Overview', icon: '▦' },
    { name: 'Transactions', icon: '⇄' },
    { name: 'Fraud Alerts', icon: '⚑' },
    { name: 'Analytics', icon: '▥' }
  ];

  stats: DashboardStat[] = [
    {
      title: 'Total Transactions',
      value: '0',
      change: 'Saved in database',
      icon: '⇄',
      color: 'blue'
    },
    {
      title: 'High Risk Transactions',
      value: '0',
      change: 'Flagged as high risk',
      icon: '⚑',
      color: 'red'
    },
    {
      title: 'Pending Alerts',
      value: '0',
      change: 'Awaiting manual review',
      icon: '◷',
      color: 'orange'
    },
    {
      title: 'Low Risk Transactions',
      value: '0',
      change: 'Classified as low risk',
      icon: '✓',
      color: 'green'
    }
  ];

  transactions: DashboardTransaction[] = [];

  ngOnInit(): void {
    this.loadDashboard();
  }

  logout(): void {
    this.auth.logout();
    this.router.navigate(['/login']);
  }

  loadDashboard(): void {
    this.loading = true;
    this.errorMessage = '';

    this.api.getDashboardSummary().subscribe({
      next: (summary: DashboardSummary) => {
        this.updateStatistics(summary);
        this.loadTransactionHistory();
      },
      error: (error) => {
        console.error('Dashboard API error:', error);
        this.errorMessage =
          'Unable to load dashboard statistics. Please check that the backend is running.';
        this.loading = false;
      }
    });
  }

  private updateStatistics(summary: DashboardSummary): void {
    this.stats = [
      {
        title: 'Total Transactions',
        value: summary.total_transactions.toLocaleString(),
        change: 'Saved in database',
        icon: '⇄',
        color: 'blue'
      },
      {
        title: 'High Risk Transactions',
        value: summary.high_risk_transactions.toLocaleString(),
        change: 'Flagged as high risk',
        icon: '⚑',
        color: 'red'
      },
      {
        title: 'Pending Alerts',
        value: summary.pending_alerts.toLocaleString(),
        change: 'Awaiting manual review',
        icon: '◷',
        color: 'orange'
      },
      {
        title: 'Low Risk Transactions',
        value: summary.low_risk_transactions.toLocaleString(),
        change: 'Classified as low risk',
        icon: '✓',
        color: 'green'
      }
    ];
  }

  private loadTransactionHistory(): void {
    this.api.getTransactions().subscribe({
      next: (data: Transaction[]) => {
        this.transactions = data.map(
          (transaction: Transaction) => ({
            id: `TXN-${String(transaction.transaction_id).padStart(4, '0')}`,
            name: `${transaction.risk_level} Risk Transaction`,
            category: 'Recorded transaction',
            amount: transaction.amount.toFixed(2),
            score: `${(transaction.fraud_score * 100).toFixed(2)}%`,
            status: transaction.risk_level,
            initials: transaction.risk_level.substring(0, 2)
          })
        );

        this.loading = false;
      },
      error: (error) => {
        console.error('Transaction API error:', error);
        this.errorMessage =
          'Statistics loaded, but transaction history could not be retrieved.';
        this.loading = false;
      }
    });
  }

  setActiveNav(name: string): void {
    this.activeNav = name;
  }
}
