from domain.interfaces import NotificationService

class ConsoleNotificationService(NotificationService):
    def send_email(self, to_email: str, subject: str, body: str):
        # Implementación concreta limpia (en producción usaría smtplib)
        print(f"\n[INFRAESTRUCTURA - EMAIL] Enviando correo a -> {to_email}")
        print(f"[ASUNTO]: {subject}")
        print(f"[CUERPO]: {body}")