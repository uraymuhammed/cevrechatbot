import discord

intents = discord.Intents.default() 
intents.message_content = True
client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f'{client.user} olarak giriş yaptık.')
@client.event
async def on_message(message):
    if message.author == client.user:
        return
    if message.content.startswith('Merhaba'):
        await message.channel.send("Merhaba ben bir çevre kirliliği hakkında bilgi veren bir sohbet botuyum size nasıl yardımcı olabilirim?")
    elif message.content.startswith('$çevre kirliliği nedir?'):
        await message.channel.send("Çevre kirliliği, doğal çevrenin insan faaliyetleri sonucunda zararlı maddelerle kirlenmesi ve bu durumun canlıların sağlığını, ekosistemi ve doğal dengeyi olumsuz etkilemesi durumudur.")
    elif message.content.startswith('çevre kirliliğini önlemek için ne yapmalıyım'):
        await message.channel.send("Çevre kirliliğini önlemek için çöplerimizi geri dönüştürmeli, su ve enerjiyi boşa harcamamalı, ağaç dikmeli ve doğayı kirletmemeliyiz. Ayrıca plastik kullanımını azaltarak, toplu taşıma veya bisiklet kullanarak ve insanları çevreyi korumaya teşvik ederek temiz bir çevreye katkı sağlayabiliriz.")
    elif message.content.startswith('Seni kim kurdu?'):
        await message.channel.send("Beni", client.user, "Yani sen kurdun")
    elif message.content.startswith("Geri dönüşüm ile çevre kirliliği arasındaki ilişki nasıldır?"):
        await message.channel.send("Geri dönüşüm, çevre kirliliğini azaltan en etkili yöntemlerden biridir; hem doğayı hem de geleceğimizi korur.")
    elif message.content.startswith("Pet şişe kapağını geri dönüştürerek yapabileceğim şeyler nelerdir?"):
        await message.channel.send("Pet şişe kapaklarını geri dönüştürerek süs eşyaları, oyunlar veya kullanışlı eşyalar yapabilirsin. Ayrıca kapakları toplayıp geri dönüşüm kutularına atarak ya da yardım kampanyalarına bağışlayarak çevreye ve insanlara fayda sağlayabilirsin.")
    elif message.content.startswith("Geri donüşüm nedir peki?):
        await message.channel.send("Geri dönüşüm, kullanılmış materyallerin işlenip yeniden üretimde kullanılmasıdır.")
    elif message.content.startswith("Teşekkür ederim bu bilgile ödevim için yeterli.Görüşmek üzere):
        await message.channel.send("Rica ederim.Umarım ödevinden iyi puan alırsın.İyi günler. ")
    else:
        await message.channel.send(message.content)

client.run("BOTUNUZUN TOKEN BURADA OLMALIDIR!")
