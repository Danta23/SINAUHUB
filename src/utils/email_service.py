"""
Email Service Module
Handles email sending for 2FA and notifications
"""

import smtplib
import random
import string
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime, timedelta
import config


class EmailService:
    """Email service handler"""
    
    def __init__(self):
        self.smtp_server = config.SMTP_SERVER
        self.smtp_port = config.SMTP_PORT
        self.sender_email = ""  # Will be configured per user
        self.sender_password = ""  # Will be configured per user
    
    @staticmethod
    def generate_2fa_code(length: int = 6) -> str:
        """Generate a random 2FA code"""
        return ''.join(random.choices(string.digits, k=length))
    
    def send_2fa_email(self, recipient_email: str, code: str) -> bool:
        """Send 2FA code via email"""
        try:
            message = MIMEMultipart("alternative")
            message["Subject"] = "E-Mading 2FA Verification Code"
            message["From"] = self.sender_email
            message["To"] = recipient_email
            
            text = f"Your E-Mading verification code is: {code}\n\nThis code will expire in 5 minutes."
            
            html = f"""\
            <html>
              <body style="font-family: Arial, sans-serif; background-color: #f5f5f5;">
                <div style="max-width: 600px; margin: 0 auto; background-color: white; padding: 20px; border-radius: 8px;">
                  <h2 style="color: #333; text-align: center;">E-Mading Verification</h2>
                  <p style="color: #666; text-align: center; font-size: 16px;">Your verification code is:</p>
                  <div style="background-color: #f0f0f0; padding: 15px; border-radius: 5px; text-align: center; margin: 20px 0;">
                    <h1 style="color: #007bff; letter-spacing: 5px; margin: 0;">{code}</h1>
                  </div>
                  <p style="color: #999; text-align: center; font-size: 12px;">This code will expire in 5 minutes.</p>
                  <p style="color: #999; text-align: center; font-size: 12px;">If you didn't request this code, please ignore this email.</p>
                </div>
              </body>
            </html>
            """
            
            part1 = MIMEText(text, "plain")
            part2 = MIMEText(html, "html")
            
            message.attach(part1)
            message.attach(part2)
            
            # Note: In production, credentials should be configured properly
            # For now, this is a template
            with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                server.starttls()
                server.login(self.sender_email, self.sender_password)
                server.sendmail(self.sender_email, recipient_email, message.as_string())
            
            return True
        except Exception as e:
            print(f"Failed to send email: {e}")
            return False
    
    def send_welcome_email(self, recipient_email: str, username: str) -> bool:
        """Send welcome email to new user"""
        try:
            message = MIMEMultipart("alternative")
            message["Subject"] = "Welcome to E-Mading!"
            message["From"] = self.sender_email
            message["To"] = recipient_email
            
            text = f"Welcome to E-Mading, {username}!\n\nYou're all set to start using the application."
            
            html = f"""\
            <html>
              <body style="font-family: Arial, sans-serif; background-color: #f5f5f5;">
                <div style="max-width: 600px; margin: 0 auto; background-color: white; padding: 20px; border-radius: 8px;">
                  <h2 style="color: #333; text-align: center;">Welcome to E-Mading!</h2>
                  <p style="color: #666; font-size: 16px;">Hi {username},</p>
                  <p style="color: #666; font-size: 16px;">Welcome to E-Mading! You're all set to start using the application.</p>
                  <p style="color: #666; font-size: 16px;">If you have any questions, feel free to contact our support team.</p>
                  <div style="text-align: center; margin-top: 30px;">
                    <a href="#" style="background-color: #007bff; color: white; padding: 10px 20px; text-decoration: none; border-radius: 5px;">Get Started</a>
                  </div>
                </div>
              </body>
            </html>
            """
            
            part1 = MIMEText(text, "plain")
            part2 = MIMEText(html, "html")
            
            message.attach(part1)
            message.attach(part2)
            
            with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                server.starttls()
                server.login(self.sender_email, self.sender_password)
                server.sendmail(self.sender_email, recipient_email, message.as_string())
            
            return True
        except Exception as e:
            print(f"Failed to send email: {e}")
            return False
