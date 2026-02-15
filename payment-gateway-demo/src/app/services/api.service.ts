// src/app/services/api.service.ts
import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';

@Injectable({ providedIn: 'root' })
export class ApiService {
  private API_URL = 'http://127.0.0.1:8000/api';

  constructor(private http: HttpClient) {}

  testConnection() {
    return this.http.get(`${this.API_URL}/payments/`);
  }

  login(credentials: any) {
    return this.http.post(`${this.API_URL}/login/`, credentials);
  }

  register(userData: any) {
    return this.http.post(`${this.API_URL}/register/`, userData);
  }

  recordPayment(paymentData: any, token: string) {
    const headers = { Authorization: `Token ${token}` };
    return this.http.post(`${this.API_URL}/payments/record/`, paymentData, { headers });
  }

  getMyPayments(token: string) {
    const headers = { Authorization: `Token ${token}` };
    return this.http.get(`${this.API_URL}/payments/`, { headers });
  }
}