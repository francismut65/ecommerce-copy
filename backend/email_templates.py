"""
Email Templates for LUXE E-Commerce
Send order confirmations, welcome emails, and notifications
"""

def get_welcome_email(user_name):
    """Welcome email for new users"""
    return {
        'subject': 'Welcome to LUXE - Your Premium Shopping Experience',
        'html': f"""
        <!DOCTYPE html>
        <html>
        <head>
            <style>
                body {{ font-family: 'Arial', sans-serif; background: #0a0a0a; color: #ffffff; }}
                .container {{ max-width: 600px; margin: 0 auto; background: #1a1a1a; padding: 40px; }}
                .header {{ text-align: center; border-bottom: 2px solid #d4af37; padding-bottom: 20px; }}
                .logo {{ font-family: 'Georgia', serif; font-size: 32px; color: #d4af37; }}
                .content {{ padding: 30px 0; }}
                .btn {{ display: inline-block; background: #d4af37; color: #0a0a0a; padding: 15px 30px; 
                       text-decoration: none; border-radius: 5px; font-weight: bold; }}
                .footer {{ text-align: center; color: #888; font-size: 12px; margin-top: 40px; }}
            </style>
        </head>
        <body>
            <div class="container">
                <div class="header">
                    <div class="logo">◆ LUXE</div>
                </div>
                <div class="content">
                    <h2 style="color: #d4af37;">Welcome, {user_name}!</h2>
                    <p>Thank you for joining LUXE, your destination for premium products.</p>
                    <p>We're excited to have you as part of our exclusive community.</p>
                    <p style="margin: 30px 0;">
                        <a href="http://localhost:8000" class="btn">Start Shopping</a>
                    </p>
                    <p>Discover our curated collection of:</p>
                    <ul style="color: #d4af37;">
                        <li>Premium Electronics</li>
                        <li>Designer Fashion</li>
                        <li>Luxury Home & Living</li>
                        <li>Sports & Outdoor Gear</li>
                        <li>Exclusive Books & Media</li>
                    </ul>
                </div>
                <div class="footer">
                    <p>LUXE E-Commerce | Premium Products, Curated Excellence</p>
                    <p>This is an automated email. Please do not reply.</p>
                </div>
            </div>
        </body>
        </html>
        """
    }

def get_order_confirmation_email(order_data):
    """Order confirmation email"""
    items_html = ''.join([
        f"""
        <tr>
            <td style="padding: 10px; border-bottom: 1px solid #2a2a2a;">
                {item['name']}
            </td>
            <td style="padding: 10px; border-bottom: 1px solid #2a2a2a; text-align: center;">
                {item['quantity']}
            </td>
            <td style="padding: 10px; border-bottom: 1px solid #2a2a2a; text-align: right;">
                ${item['price']:.2f}
            </td>
        </tr>
        """
        for item in order_data['items']
    ])
    
    return {
        'subject': f"Order Confirmation #{order_data['order_id']} - LUXE",
        'html': f"""
        <!DOCTYPE html>
        <html>
        <head>
            <style>
                body {{ font-family: 'Arial', sans-serif; background: #0a0a0a; color: #ffffff; }}
                .container {{ max-width: 600px; margin: 0 auto; background: #1a1a1a; padding: 40px; }}
                .header {{ text-align: center; border-bottom: 2px solid #d4af37; padding-bottom: 20px; }}
                .logo {{ font-family: 'Georgia', serif; font-size: 32px; color: #d4af37; }}
                .success-badge {{ background: #4caf50; color: white; padding: 10px 20px; 
                                 border-radius: 20px; display: inline-block; margin: 20px 0; }}
                table {{ width: 100%; border-collapse: collapse; margin: 20px 0; }}
                .total-row {{ font-weight: bold; color: #d4af37; font-size: 18px; }}
                .footer {{ text-align: center; color: #888; font-size: 12px; margin-top: 40px; }}
            </style>
        </head>
        <body>
            <div class="container">
                <div class="header">
                    <div class="logo">◆ LUXE</div>
                </div>
                <div style="text-align: center;">
                    <div class="success-badge">✓ Order Confirmed</div>
                </div>
                <div style="padding: 30px 0;">
                    <h2 style="color: #d4af37;">Thank you for your order!</h2>
                    <p>Your order has been confirmed and will be processed shortly.</p>
                    
                    <div style="background: #0a0a0a; padding: 20px; border-radius: 8px; margin: 20px 0;">
                        <p><strong>Order ID:</strong> {order_data['order_id']}</p>
                        <p><strong>Transaction ID:</strong> {order_data['transaction_id']}</p>
                        <p><strong>Date:</strong> {order_data['date']}</p>
                    </div>
                    
                    <h3 style="color: #d4af37;">Order Details</h3>
                    <table>
                        <thead>
                            <tr style="color: #d4af37; border-bottom: 2px solid #d4af37;">
                                <th style="padding: 10px; text-align: left;">Item</th>
                                <th style="padding: 10px; text-align: center;">Qty</th>
                                <th style="padding: 10px; text-align: right;">Price</th>
                            </tr>
                        </thead>
                        <tbody>
                            {items_html}
                            <tr class="total-row">
                                <td colspan="2" style="padding: 20px 10px 10px;">Total</td>
                                <td style="padding: 20px 10px 10px; text-align: right;">
                                    ${order_data['total']:.2f}
                                </td>
                            </tr>
                        </tbody>
                    </table>
                    
                    <p style="margin-top: 30px; color: #b8b8b8;">
                        We'll send you a shipping confirmation email with tracking information once your order ships.
                    </p>
                </div>
                <div class="footer">
                    <p>LUXE E-Commerce | Premium Products, Curated Excellence</p>
                    <p>Questions? Contact us at support@luxestore.com</p>
                </div>
            </div>
        </body>
        </html>
        """
    }

def get_shipping_notification_email(order_data, tracking_number):
    """Shipping notification email"""
    return {
        'subject': f"Your Order #{order_data['order_id']} Has Shipped!",
        'html': f"""
        <!DOCTYPE html>
        <html>
        <head>
            <style>
                body {{ font-family: 'Arial', sans-serif; background: #0a0a0a; color: #ffffff; }}
                .container {{ max-width: 600px; margin: 0 auto; background: #1a1a1a; padding: 40px; }}
                .header {{ text-align: center; border-bottom: 2px solid #d4af37; padding-bottom: 20px; }}
                .logo {{ font-family: 'Georgia', serif; font-size: 32px; color: #d4af37; }}
                .tracking-box {{ background: #0a0a0a; padding: 20px; border-radius: 8px; 
                                margin: 20px 0; text-align: center; }}
                .tracking-number {{ font-size: 24px; color: #d4af37; font-weight: bold; 
                                   letter-spacing: 2px; }}
                .btn {{ display: inline-block; background: #d4af37; color: #0a0a0a; 
                       padding: 15px 30px; text-decoration: none; border-radius: 5px; 
                       font-weight: bold; margin-top: 20px; }}
                .footer {{ text-align: center; color: #888; font-size: 12px; margin-top: 40px; }}
            </style>
        </head>
        <body>
            <div class="container">
                <div class="header">
                    <div class="logo">◆ LUXE</div>
                </div>
                <div style="padding: 30px 0;">
                    <h2 style="color: #d4af37;">Your Order is On Its Way! 📦</h2>
                    <p>Great news! Your order #{order_data['order_id']} has been shipped and is on its way to you.</p>
                    
                    <div class="tracking-box">
                        <p style="color: #b8b8b8; margin-bottom: 10px;">Tracking Number</p>
                        <div class="tracking-number">{tracking_number}</div>
                        <a href="https://tracking.example.com/{tracking_number}" class="btn">
                            Track Your Package
                        </a>
                    </div>
                    
                    <p>Estimated delivery: 3-5 business days</p>
                    <p style="color: #b8b8b8; font-size: 14px; margin-top: 20px;">
                        You'll receive updates as your package moves closer to you.
                    </p>
                </div>
                <div class="footer">
                    <p>LUXE E-Commerce | Premium Products, Curated Excellence</p>
                    <p>Questions? Contact us at support@luxestore.com</p>
                </div>
            </div>
        </body>
        </html>
        """
    }

def get_password_reset_email(reset_link):
    """Password reset email"""
    return {
        'subject': 'Reset Your LUXE Password',
        'html': f"""
        <!DOCTYPE html>
        <html>
        <head>
            <style>
                body {{ font-family: 'Arial', sans-serif; background: #0a0a0a; color: #ffffff; }}
                .container {{ max-width: 600px; margin: 0 auto; background: #1a1a1a; padding: 40px; }}
                .header {{ text-align: center; border-bottom: 2px solid #d4af37; padding-bottom: 20px; }}
                .logo {{ font-family: 'Georgia', serif; font-size: 32px; color: #d4af37; }}
                .btn {{ display: inline-block; background: #d4af37; color: #0a0a0a; 
                       padding: 15px 30px; text-decoration: none; border-radius: 5px; 
                       font-weight: bold; margin: 20px 0; }}
                .warning {{ background: #ff9800; color: #000; padding: 15px; 
                           border-radius: 5px; margin: 20px 0; }}
                .footer {{ text-align: center; color: #888; font-size: 12px; margin-top: 40px; }}
            </style>
        </head>
        <body>
            <div class="container">
                <div class="header">
                    <div class="logo">◆ LUXE</div>
                </div>
                <div style="padding: 30px 0;">
                    <h2 style="color: #d4af37;">Reset Your Password</h2>
                    <p>We received a request to reset your password for your LUXE account.</p>
                    <p>Click the button below to reset your password:</p>
                    
                    <div style="text-align: center;">
                        <a href="{reset_link}" class="btn">Reset Password</a>
                    </div>
                    
                    <div class="warning">
                        <strong>⚠ Security Notice:</strong><br>
                        This link will expire in 1 hour. If you didn't request this reset, 
                        please ignore this email and your password will remain unchanged.
                    </div>
                    
                    <p style="color: #b8b8b8; font-size: 14px;">
                        If the button doesn't work, copy and paste this link into your browser:<br>
                        <span style="color: #d4af37; word-break: break-all;">{reset_link}</span>
                    </p>
                </div>
                <div class="footer">
                    <p>LUXE E-Commerce | Premium Products, Curated Excellence</p>
                    <p>This is an automated security email.</p>
                </div>
            </div>
        </body>
        </html>
        """
    }

# Example usage
if __name__ == '__main__':
    print("""
    ╔════════════════════════════════════════╗
    ║  LUXE Email Templates                  ║
    ╚════════════════════════════════════════╝
    
    Available Templates:
    1. Welcome Email - get_welcome_email(name)
    2. Order Confirmation - get_order_confirmation_email(order_data)
    3. Shipping Notification - get_shipping_notification_email(order_data, tracking)
    4. Password Reset - get_password_reset_email(reset_link)
    
    To send emails, integrate with:
    - SendGrid
    - Amazon SES
    - Mailgun
    - SMTP (Gmail, etc.)
    
    Example Integration:
    
    from email.mime.text import MIMEText
    from email.mime.multipart import MIMEMultipart
    import smtplib
    
    def send_email(to_email, template):
        msg = MIMEMultipart('alternative')
        msg['Subject'] = template['subject']
        msg['From'] = 'noreply@luxestore.com'
        msg['To'] = to_email
        
        html_part = MIMEText(template['html'], 'html')
        msg.attach(html_part)
        
        with smtplib.SMTP('smtp.gmail.com', 587) as server:
            server.starttls()
            server.login('your-email@gmail.com', 'your-app-password')
            server.send_message(msg)
    """)
