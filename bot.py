import discord, random, os

# A variável intents armazena as permissões do bot
intents = discord.Intents.default()
# Ativar a permissão para ler o conteúdo das mensagens
intents.message_content = True
# Criar um bot e passar as permissões
client = discord.Client(intents=intents)

globals()["prefix"] = "$"

def setPrefix(newPrefix):
    globals()["prefix"] = newPrefix

@client.event
async def on_ready():
    print(f'Fizemos login como {client.user}')
    await client.get_channel(1494425106821284070).send("Bot entrou!")

@client.event
async def on_message(message):
    prefix = globals()["prefix"]
    args = message.content.split(" ")
    if message.author == client.user:
        return
    if message.content.lower().startswith(prefix + 'oi'):
        await message.channel.send("Oi!")
    elif message.content.lower().startswith(prefix + 'tchau'):
        await message.channel.send("\U0001f642")
    elif message.content.lower().startswith(prefix + 'abcd'):
        await message.channel.send("...e, f, g, h...")
    elif args[0].lower() == prefix + "loopsay" and args[1] and args[2]:
        try:
            await message.channel.send(message.content.split(" ", 1)[-1].rsplit(" ", 1)[0] * int(args[-1]))
        except Exception as e:
            print(e)
            await message.channel.send("""Você tentou usar o comando loopsay, mas algo deu errado. Seu comando está escrito corretamente? (Exemplo: "loopsay abc 5")""")
    elif args[0].lower() == prefix + "prefix" and args[1]:
        try:
            setPrefix(args[1][0])
            await message.channel.send('Prefixo mudado para "' + globals()["prefix"] + '"! (caso tenha problemas, fale "!originalprefix")')
        except:
            await message.channel.send("Erro.")
    elif message.content.lower() == "!originalprefix":
            setPrefix("$")
            await message.channel.send('Prefixo mudado para "$"!')
    elif message.content.lower().startswith(prefix + 'comandos'):
        await message.channel.send("""Os comandos atuais são: "hello", "bye", "abcd", "loopsay (usa 2 argumentos, texto e número)", "image", "prefix (novo prefixo)", "!originalprefix". (todos menos "!originalprefix" devem começar com "$" para o bot saber que está falando com ele)""")
    elif message.content.lower().startswith(prefix + 'imagem'):
        await message.channel.send(file=discord.File(open('Bot/images/' + random.choice(os.listdir("Bot/images")), "rb")))
    elif message.content.startswith(prefix):
        await message.channel.send("desculpe, não entendi, pode repetir por favor?")

client.run("TOKEN")
