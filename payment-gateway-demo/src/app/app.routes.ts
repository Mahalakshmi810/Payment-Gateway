import { Routes } from '@angular/router';

export const routes: Routes = [
  {
    path: 'payment/:orderId',
    loadComponent: () => import('./payment/payment-gateway/payment-gateway.component').then(m => m.PaymentGatewayComponent)
  },
  {
    path: 'payment-status/:orderId',
    loadComponent: () => import('./payment/payment-status/payment-status.component').then(m => m.PaymentStatusComponent)
  },
  {
    path: '',
    redirectTo: 'payment/ORD123',
    pathMatch: 'full'
  },
  {
    path: '**',
    redirectTo: 'payment/ORD123'
  }
];