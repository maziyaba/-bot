import discord
from discord.ext import commands, tasks
import os

# ペットの名前と状態
pet_name = "名前未設定"
hunger = 0      # 0=満腹, 数字が大きいほどお腹すき
happiness = 10  # 0=悲しい, 10=満足

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

# ペットの名前を変更
@bot.command()
async def rename(ctx, *, new_name):
    global pet_name
    pet_name = new_name
    await ctx.send(f"ペットの名前を **{pet_name}** に変更したよ！")

# ペットにご飯をあげる
@bot.command()
async def feed(ctx):
    global hunger
    hunger = max(hunger - 2, 0)
    await ctx.send(f"{pet_name} にご飯をあげたよ！お腹が {hunger} になったよ。")

# ペットと遊ぶ
@bot.command()
async def play(ctx):
    global happiness
    happiness = min(happiness + 2, 10)
    await ctx.send(f"{pet_name} と遊んだよ！元気度は {happiness} になったよ。")

# ペットの状態を確認
@bot.command()
async def status(ctx):
    await ctx.send(f"{pet_name} の状態\nお腹: {hunger}\n元気度: {happiness}")

# 自動でお腹が減るタイマー（30分ごと）
@tasks.loop(minutes=30)
async def hunger_tick():
    global hunger
    hunger += 1
    if hunger >= 5:
        # あるチャンネルに自動でメッセージを送る
        channel = bot.get_channel(1397695815757070500)  # ←ここに通知したいチャンネルID
        if channel:
            await channel.send(f"{pet_name} が空腹です！")

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")
    hunger_tick.start()

# Botトークン
bot.run(os.environ["TOKEN"])
