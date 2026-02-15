// src/app/test-login/test-login.component.ts
import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { HttpClient } from '@angular/common/http';

@Component({
  selector: 'app-test-login',
  standalone: true,  // ✅ THIS IS IMPORTANT
  imports: [CommonModule, FormsModule],
  template: `
    <div style="padding: 20px;">
      <h2>🔐 Login Test</h2>
      
      <div style="margin-bottom: 10px;">
        <input [(ngModel)]="username" placeholder="Username" style="margin-right: 10px;">
        <input [(ngModel)]="password" type="password" placeholder="Password">
      </div>
      
      <button (click)="login()" style="padding: 10px; background: green; color: white;">
        Login
      </button>

      <div *ngIf="loading">Logging in...</div>
      
      <div *ngIf="token" style="color: green; margin-top: 20px;">
        ✅ Login successful!
        <p><strong>Token:</strong> {{ token }}</p>
        <p><strong>User:</strong> {{ user | json }}</p>
      </div>
      
      <div *ngIf="error" style="color: red; margin-top: 20px;">
        ❌ Login failed: {{ error }}
      </div>
    </div>
  `
})
export class TestLoginComponent {
  username = 'testuser';
  password = 'user123';
  loading = false;
  token = '';
  user: any = null;
  error = '';

  constructor(private http: HttpClient) {}

  login() {
    this.loading = true;
    this.error = '';
    
    this.http.post('http://127.0.0.1:8000/api/login/', {
      username: this.username,
      password: this.password
    }).subscribe({
      next: (res: any) => {
        this.loading = false;
        this.token = res.token;
        this.user = res.user;
        localStorage.setItem('token', res.token);
        localStorage.setItem('user', JSON.stringify(res.user));
        console.log('✅ Login successful!', res);
      },
      error: (err) => {
        this.loading = false;
        this.error = err.error?.detail || err.message;
        console.error('❌ Login failed:', err);
      }
    });
  }
}