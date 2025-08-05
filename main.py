from machine import Pin
from utime import sleep

print("Hello, ESP32!")

ledVerde = Pin(15, Pin.OUT)
ledVermelho = Pin(13, Pin.OUT)
ledAmarelo = Pin(12, Pin.OUT)


while True:
  ledVerde.on()
  print("luz Verde Ligada")
  sleep(20)
  
  ledVerde.off()
  print("luz Verde Desligada")
  sleep(0.5)

  ledAmarelo.on()
  print("luz Amarela Ligada")
  sleep(10)

  ledAmarelo.off()
  print("luz Amarela Desligada")
  sleep(0.5)

  ledVermelho.on()
  print("luz Vermelha Ligada")
  sleep(7)

  ledVermelho.off()
  print("luz Vermela Desligada")
  sleep(0.5)