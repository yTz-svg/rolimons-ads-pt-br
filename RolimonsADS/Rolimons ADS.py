import requests
import time
import json
from discord_webhook import DiscordWebhook, DiscordEmbed

INTERVAL_SECONDS = 1830

session = requests.session() 
session.cookies['_RoliData'] = '000' 
session.cookies['_RoliVerification'] = '000'

url = 'https://www.rolimons.com/tradeapi/create' 

tradead = {
  "player_id": 0000000,
  "offer_item_ids":[0000000,],
  "request_item_ids": [],
  "request_tags": ["any"],
}

WEBHOOK_URL = ''

if not WEBHOOK_URL:
    print("[AVISO] Webhook não configurado. Notificações do Discord estão desabilitadas.")

while True: 
  try:
    post = session.post(url, json=tradead, timeout=30)
    postJson = json.loads(post.text)
    
    success = postJson.get('success', False)
    print(f"Status: {'Sucesso' if success else 'Falha'}")
    print(post.text)
    
    messageLiteral = 'A TradeAd foi publicada com sucesso.' if success else 'Houve uma falha na publicação da TradeAd.'
    myColor = '32a852' if success else 'f70a0a' 
    
    errorMessage = postJson.get('message', 'Erro desconhecido')
    
    builtDescription = 'A TradeAd foi publicada sem objeções do servidor, uma nova TradeAd será postada em breve.' if success else f'Ocorreu um erro ao criar uma nova TradeAd. Uma nova tentativa de postagem será feita em alguns minutos. A resposta dada pelo servidor foi:\n\n> Mensagem do servidor: `{errorMessage}`.'

    fakeContent = '' if success else '@here'

    if WEBHOOK_URL:
      try:
        myWebhook = DiscordWebhook(url=WEBHOOK_URL, content=fakeContent)
        myEmbed = DiscordEmbed(title=messageLiteral, description=builtDescription, color=myColor)
        myEmbed.set_timestamp()
        myWebhook.add_embed(myEmbed)
        webhookResponse = myWebhook.execute()
      except Exception as webhook_error:
        print(f"[ERRO] Falha ao enviar webhook: {webhook_error}")
    
    time.sleep(INTERVAL_SECONDS)
    
  except requests.exceptions.RequestException as req_error:
    print(f"[ERRO] Erro na requisição: {req_error}")
    print("Tentando novamente em 5 minutos...")
    time.sleep(300)
  except Exception as e:
    print(f"[ERRO] Erro inesperado: {e}")
    print("Tentando novamente em 5 minutos...")
    time.sleep(300)
