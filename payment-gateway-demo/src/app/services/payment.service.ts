import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';

@Injectable({
  providedIn: 'root'
})
export class PaymentService {
  private apiUrl = 'http://localhost:5000/api';

  constructor(private http: HttpClient) { }

  processPayment(paymentData: any): Observable<any> {
    return this.http.post(`${this.apiUrl}/payment/process`, paymentData);
  }

  simulateBankPayment(paymentData: any): Observable<any> {
    return this.http.post(`${this.apiUrl}/payment/simulate-bank`, paymentData);
  }
}