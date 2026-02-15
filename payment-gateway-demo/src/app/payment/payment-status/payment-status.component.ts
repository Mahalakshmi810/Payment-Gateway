import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { ActivatedRoute } from '@angular/router';

@Component({
  selector: 'app-payment-status',
  standalone: true,
  imports: [CommonModule],
  templateUrl: './payment-status.component.html',
  styleUrls: ['./payment-status.component.css']
})
export class PaymentStatusComponent implements OnInit {
  orderId: string = '';
  status: 'success' | 'failed' | 'processing' = 'processing';
  transactionId: string = '';
  date: Date = new Date();
  orderAmount: number = 0;
  customerName: string = '';

  constructor(private route: ActivatedRoute) {}

  ngOnInit(): void {
    this.orderId = this.route.snapshot.paramMap.get('orderId') || '';
    const queryStatus = this.route.snapshot.queryParamMap.get('status') as any;
    
    // Get additional data from query params
    this.route.queryParams.subscribe(params => {
      this.customerName = params['customer'] || 'Customer';
      this.orderAmount = parseFloat(params['amount']) || 0;
    });
    
    this.transactionId = `TXN${Date.now().toString().slice(-8)}${Math.floor(Math.random() * 1000)}`;
    
    if (queryStatus === 'success' || queryStatus === 'failed') {
      this.status = queryStatus;
    } else {
      setTimeout(() => {
        this.status = Math.random() > 0.3 ? 'success' : 'failed';
      }, 2000);
    }
      // After determining status, save transaction
  setTimeout(() => {
    this.status = Math.random() > 0.3 ? 'success' : 'failed';
    
    // Save transaction to history
    this.saveTransactionToHistory();
  }, 2000);
}

private saveTransactionToHistory(): void {
  const transaction = {
    id: this.transactionId,
    orderId: this.orderId,
    amount: this.orderAmount,
    status: this.status,
    date: new Date().toISOString(),
    customer: this.customerName,
    paymentMethod: 'card' // You can track this from payment form
  };
  
  // Get existing history or create new
  let history = JSON.parse(localStorage.getItem('paymentHistory') || '[]');
  
  // Add new transaction
  history.unshift(transaction); // Add to beginning
  
  // Keep only last 50 transactions
  if (history.length > 50) {
    history = history.slice(0, 50);
  }
  
  // Save back to localStorage
  localStorage.setItem('paymentHistory', JSON.stringify(history));
  
  console.log('Transaction saved:', transaction);
  }
  downloadReceipt(): void {
  // Create receipt content
  const receipt = `
    ==================================
            PAYMENT RECEIPT
    ==================================
    
    Transaction ID: ${this.transactionId}
    Order ID: ${this.orderId}
    Date: ${this.date.toLocaleString()}
    Status: ${this.status.toUpperCase()}
    
    ----------------------------------
    Customer: ${this.customerName}
    Amount: $${this.orderAmount.toFixed(2)}
    
    ----------------------------------
    Thank you for your payment!
    
    ==================================
            ShopEasy Store
    ==================================
  `;
  
  // Create downloadable file
  const blob = new Blob([receipt], { type: 'text/plain' });
  const url = window.URL.createObjectURL(blob);
  const a = document.createElement('a');
  
  a.href = url;
  a.download = `receipt-${this.transactionId}.txt`;
  document.body.appendChild(a);
  a.click();
  document.body.removeChild(a);
  window.URL.revokeObjectURL(url);
  
  // Show confirmation
  alert('Receipt downloaded successfully!');
}
  goBackToStore(): void {
  // Always open in new tab
  const storeUrl = 'http://localhost:3000';
  
  console.log('Redirecting to store:', storeUrl);
  
  // Try to open in current tab first
  try {
    window.location.href = storeUrl;
  } catch (e) {
    // If that fails, open in new tab
    window.open(storeUrl, '_blank');
  }
  
  // Also show instructions
  alert(`Redirecting to e-commerce store.\n\nIf it doesn't open automatically, please visit:\n${storeUrl}`);
}
  tryAgain(): void {
    window.location.reload();
  }
}