// src/app/app.component.ts
import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { HttpClientModule } from '@angular/common/http';
import { TestApiComponent } from './test-api/test-api.component';
import { TestLoginComponent } from './test-login/test-login.component';

@Component({
  selector: 'app-root',
  standalone: true,  // ✅ THIS IS IMPORTANT
  imports: [
    CommonModule, 
    FormsModule, 
    HttpClientModule,
    TestApiComponent,  // Import components, don't declare them
    TestLoginComponent
  ],
  template: `
    <div style="display: flex; gap: 20px; padding: 20px;">
      <div style="flex: 1; border-right: 1px solid #ccc; padding-right: 20px;">
        <app-test-api></app-test-api>
      </div>
      <div style="flex: 1; padding-left: 20px;">
        <app-test-login></app-test-login>
      </div>
    </div>
  `
})
export class AppComponent {}