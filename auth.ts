
import { Injectable, inject } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable, tap } from 'rxjs';

export interface User {
  id: number;
  email: string;
  full_name: string;
  role: string;
  is_active: boolean;
}

export interface LoginResponse {
  access_token: string;
  token_type: string;
  user: User;
}

export interface LoginCredentials {
  email: string;
  password: string;
}

@Injectable({
  providedIn: 'root'
})
export class Auth {

  private http = inject(HttpClient);

  private baseUrl = 'http://127.0.0.1:8000/api/v1/auth';

  private readonly TOKEN_KEY = 'finguard_access_token';
  private readonly USER_KEY = 'finguard_user';

  // Authenticate user through FastAPI
  login(credentials: LoginCredentials): Observable<LoginResponse> {

    return this.http.post<LoginResponse>(
      `${this.baseUrl}/login`,
      credentials
    ).pipe(
      tap((response: LoginResponse) => {

        // Store JWT token for the current browser session
        sessionStorage.setItem(
          this.TOKEN_KEY,
          response.access_token
        );

        // Store authenticated user information
        sessionStorage.setItem(
          this.USER_KEY,
          JSON.stringify(response.user)
        );

      })
    );
  }

  // Retrieve stored JWT token
  getToken(): string | null {
    return sessionStorage.getItem(this.TOKEN_KEY);
  }

  // Retrieve logged-in user
  getUser(): User | null {

    const userData = sessionStorage.getItem(this.USER_KEY);

    if (!userData) {
      return null;
    }

    try {
      return JSON.parse(userData) as User;
    } catch {
      this.logout();
      return null;
    }
  }

  // Check authentication status
  isAuthenticated(): boolean {
    return !!this.getToken();
  }

  // Clear session and log out
  logout(): void {
    sessionStorage.removeItem(this.TOKEN_KEY);
    sessionStorage.removeItem(this.USER_KEY);
  }
}
