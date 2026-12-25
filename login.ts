
import { Component, inject } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { Router } from '@angular/router';

import { Auth } from '../../services/auth';

@Component({
  selector: 'app-login',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './login.html',
  styleUrl: './login.css'
})
export class Login {

  private auth = inject(Auth);
  private router = inject(Router);

  email = '';
  password = '';

  showPassword = false;
  loading = false;
  errorMessage = '';

  onLogin(): void {

    this.errorMessage = '';

    if (!this.email.trim() || !this.password) {
      this.errorMessage = 'Please enter your email and password.';
      return;
    }

    this.loading = true;

    this.auth.login({
      email: this.email.trim().toLowerCase(),
      password: this.password
    }).subscribe({

      next: (response) => {

        console.log(
          'Authentication successful. Role:',
          response.user.role
        );

        this.loading = false;

        this.router.navigate(['/dashboard']);

      },

      error: (error) => {

        console.error('Login error:', error);

        this.loading = false;

        if (error.status === 401) {
          this.errorMessage = 'Invalid email or password.';
        }
        else if (error.status === 403) {
          this.errorMessage = 'Your account is inactive. Contact your administrator.';
        }
        else if (error.status === 0) {
          this.errorMessage = 'Unable to connect to the server. Please check your backend.';
        }
        else {
          this.errorMessage = 'Something went wrong. Please try again.';
        }

      }

    });

  }

  togglePassword(): void {
    this.showPassword = !this.showPassword;
  }

}
