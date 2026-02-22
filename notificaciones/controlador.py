import smtplib, ssl
from email.message import EmailMessage

class ControladorCorreo():
  def __init__(self):
    self.email = 'iafsspeedcuber@gmail.com' # Correo desde donde va a ser enviado
    self.password = 'tdbw nsop movb csvp' # Contraseña que da google para utilizar la cuenta
    self.correos = ['adrianoswaldohernandez@gmail.com', 'dac.25a@gmail.com', 'edumoralez2205@gmail.com', 'jestebanramirezcastro@gmail.com', 'irvingfrancodev@gmail.com', 'oscar.mg377@gmail.com', 'estradaryolanda@gmail.com'] # Correos destino
  
  def enviar_correo(self, mensaje, indice, asunto):
    # Conexión segura
    contexto = ssl.create_default_context()
    
    try:
      # Conectar al servidor y loguearse
      server = smtplib.SMTP('smtp.gmail.com', 587)
      server.ehlo() 
      server.starttls(context=contexto) # Secure the connection
      server.ehlo()
      server.login(self.email, self.password)
      
      # Crear mensaje
      email = EmailMessage()
      email["From"] = self.email
      email["To"] = self.correos[indice]
      email["Subject"] = asunto
      email.set_content(mensaje)
      
      # Mandar mensaje
      server.sendmail(self.email, self.correos[indice], email.as_string())
      print('Correo mandado con éxito')
    except Exception as e:
        print(e)
    finally:
        server.quit() 
