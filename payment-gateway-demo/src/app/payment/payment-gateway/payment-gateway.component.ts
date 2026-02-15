import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { ReactiveFormsModule, FormBuilder, FormGroup, Validators } from '@angular/forms';
import { ActivatedRoute, Router } from '@angular/router';

@Component({
  selector: 'app-payment-gateway',
  standalone: true,
  imports: [CommonModule, ReactiveFormsModule],
  templateUrl: './payment-gateway.component.html',
  styleUrls: ['./payment-gateway.component.css']
})
export class PaymentGatewayComponent implements OnInit {
  orderId: string = '';
  orderAmount: number = 0;
  customerName: string = '';
  customerEmail: string = '';
  items: any[] = [];
  paymentForm: FormGroup;
  paymentMethods = ['card', 'upi', 'netbanking'];
  selectedMethod: string = 'card';
  isLoading = false;

  constructor(
    private route: ActivatedRoute,
    private router: Router,
    private fb: FormBuilder
  ) {
    this.paymentForm = this.fb.group({
      cardNumber: ['', [Validators.required, Validators.pattern(/^\d{16}$/)]],
      expiryMonth: ['', [Validators.required, Validators.pattern(/^(0[1-9]|1[0-2])$/)]],
      expiryYear: ['', [Validators.required, Validators.pattern(/^\d{4}$/)]],
      cvv: ['', [Validators.required, Validators.pattern(/^\d{3,4}$/)]],
      cardHolder: ['', Validators.required],
      upiId: [''],
      bank: ['']
    });
  }

  ngOnInit(): void {
    // Get order ID from URL
    this.orderId = this.route.snapshot.paramMap.get('orderId') || '';
    
    // Get query parameters
    this.route.queryParams.subscribe(params => {
      this.customerName = params['customer'] || 'Customer';
      this.customerEmail = params['email'] || 'customer@example.com';
      this.orderAmount = parseFloat(params['amount']) || 0;
      
      // Parse items from JSON string
      if (params['items']) {
        try {
          this.items = JSON.parse(params['items']);
        } catch (e) {
          this.items = [];
          console.error('Error parsing items:', e);
        }
      }
      
      console.log('Received order:', {
        orderId: this.orderId,
        customer: this.customerName,
        amount: this.orderAmount,
        itemCount: this.items.length
      });
    });
  }

  selectPaymentMethod(method: string): void {
    this.selectedMethod = method;
  }

  onSubmit(): void {
    if (this.paymentForm.invalid) {
      this.markFormGroupTouched(this.paymentForm);
      return;
    }

    this.isLoading = true;
    
    // Simulate payment processing
    setTimeout(() => {
      this.isLoading = false;
      const isSuccess = Math.random() > 0.3; // 70% success rate
      
      if (isSuccess) {
        this.router.navigate(['/payment-status', this.orderId], {
          queryParams: { 
            status: 'success',
            customer: this.customerName,
            amount: this.orderAmount
          }
        });
      } else {
        this.router.navigate(['/payment-status', this.orderId], {
          queryParams: { 
            status: 'failed',
            customer: this.customerName,
            amount: this.orderAmount
          }
        });
      }
    }, 2000);
  }

  private markFormGroupTouched(formGroup: FormGroup) {
    Object.values(formGroup.controls).forEach(control => {
      control.markAsTouched();
      if (control instanceof FormGroup) {
        this.markFormGroupTouched(control);
      }
    });
  }
}