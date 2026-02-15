// src/app/test-api/test-api.component.ts
import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import { HttpClient } from '@angular/common/http';

@Component({
  selector: 'app-test-api',
  standalone: true,  // ✅ THIS IS IMPORTANT
  imports: [CommonModule],
  template: `
    <div style="padding: 20px;">
      <h2>🔌 Django Connection Test</h2>
      
      <button (click)="testConnection()" style="padding: 10px; background: blue; color: white;">
        Test Django Connection
      </button>

      <div *ngIf="loading">Loading...</div>
      
      <div *ngIf="success" style="color: green; margin-top: 20px;">
        ✅ Success! Django is reachable!
        <pre>{{ response | json }}</pre>
      </div>
      
      <div *ngIf="error" style="color: red; margin-top: 20px;">
        ❌ Error: {{ error }}
      </div>
    </div>
  `
})
export class TestApiComponent {
  loading = false;
  success = false;
  error = '';
  response: any = null;

  constructor(private http: HttpClient) {}

  testConnection() {
    this.loading = true;
    this.success = false;
    this.error = '';

    this.http.get('http://127.0.0.1:8000/api/').subscribe({
      next: (res) => {
        this.loading = false;
        this.success = true;
        this.response = res;
        console.log('✅ Django connected!', res);
      },
      error: (err) => {
        this.loading = false;
        this.error = err.message;
        console.error('❌ Connection failed:', err);
      }
    });
  }
}