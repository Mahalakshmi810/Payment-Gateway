import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';

export interface Order {
  orderId: string;
  customerName: string;
  customerEmail: string;
  items: any[];
  amount: number;
  status: string;
}

@Injectable({
  providedIn: 'root'
})
export class OrderService {
  private apiUrl = 'http://localhost:5000/api';

  constructor(private http: HttpClient) { }

  getOrder(orderId: string): Observable<any> {
    return this.http.get(`${this.apiUrl}/orders/status/${orderId}`);
  }
}