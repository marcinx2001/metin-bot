import discord
from discord.ext import commands
import asyncio

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Bot {bot.user} jest online!")
    await bot.change_presence(activity=discord.Game("Metin2 Timery"))

@bot.command(name="timer")
async def timer(ctx, czas: str, powtorz: str = "1", *, nazwa: str = "Timer"):
    try:
        # Zamiana czasu (5m, 2h, 30s itp.)
        if czas.endswith('m'):
            sekundy = int(czas[:-1]) * 60
        elif czas.endswith('h'):
            sekundy = int(czas[:-1]) * 3600
        elif czas.endswith('s'):
            sekundy = int(czas[:-1])
        else:
            sekundy = int(czas)

        ile_razy = int(powtorz)

        for r in range(ile_razy):
            embed = discord.Embed(title=f"⏱ Timer Metin2 #{r+1}/{ile_razy}", 
                                description=f"**{nazwa}**\nCzas: {czas}", 
                                color=0x00ff00)
            msg = await ctx.send(embed=embed)

            for i in range(sekundy, 0, -1):
                await asyncio.sleep(1)
                minuty, sek = divmod(i, 60)
                await msg.edit(embed=discord.Embed(
                    title=f"⏱ Timer Metin2 #{r+1}/{ile_razy}",
                    description=f"**{nazwa}**\nPozostało: **{minuty}m {sek}s**",
                    color=0xff9900
                ))

            await msg.edit(embed=discord.Embed(
                title="✅ Timer skończony!",
                description=f"**{nazwa}**",
                color=0xff0000
            ))
            
            await ctx.send(
    f"@everyone 🔥 Timer `{nazwa}` się skończył!",
    allowed_mentions=discord.AllowedMentions(everyone=True)
)

            if r + 1 < ile_razy:
                await asyncio.sleep(3)  # 3 sekundy przerwy między powtórzeniami

    except:
        await ctx.send("**Poprawna składnia:**\n`!timer 5m 3 Metin Orichalcon` ← powtórzy 3 razy co 5 minut\n`!timer 2h 1 Boss` ← jeden raz")

bot.run("MTUwNjgyNTk3MTAyNDY2MjYyOA.G4YEiC.OluMGahapM69Q_KkxurtfdeJTa0rDu6JXnEIdU")