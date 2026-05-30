from domain.interfaces import MessageService

class SmsNotificationService(MessageService):
    def send_sms(self, user_id: str, text: str):
        print(f"\n[INFRAESTRUCTURA - SMS] Enviando alerta a celular de {user_id}:")
        print(f"-> Contenido: {text}")