import discord
import os
import json
import random
from replit import db
from keep_alive import keep_alive
from discord.ext import commands
import time
import asyncio
from discord.ext.commands import Bot
import youtube_dl
from discord.utils import get
from discord import FFmpegPCMAudio
from os import system
import pyfiglet
import logging
from random import randint
from random import choice as randchoice
import datetime
import aiohttp
import typing as t
import re 
import requests



''''
def get_prefix(client, message):
  with open('prefixes.json', 'r') as f:
    prefixes = json.load(f)
    return prefixes[str(message.guild.id)]
'''

intents = discord.Intents(members=True)
client=discord.Client(intents=intents)


das = "$"

''''
import akinator
from akinator.async_aki import Akinator
'''
intents = discord.Intents.all()
client = discord.Client(intents=intents)


settings = {"POLL_DURATION" : 60}



bot = commands.Bot(command_prefix = '$', help_command=None)
client = commands.Bot(command_prefix = '$')



Var = ''
amounts = {}
TOKEN = "redacted"

ListOfGuess = ['1', '2', '3', '4', '5', 'one', 'two', 'three', 'four', 'five']



bot.colors = {
  'WHITE': 0xFFFFFF,
  'AQUA': 0x1ABC9C,
  'GREEN': 0x2ECC71,
  'BLUE': 0x3498DB,
  'PURPLE': 0x9B59B6,
  'SPECIAL_PURPLE': 0xAD91FF,
  'LUMINOUS_VIVID_PINK': 0xE91E63,
  'GOLD': 0xF1C40F,
  'ORANGE': 0xE67E22,
  'RED': 0xE74C3C,
  'NAVY': 0x34495E,
  'DARK_AQUA': 0x11806A,
  'DARK_GREEN': 0x1F8B4C,
  'DARK_BLUE': 0x206694,
  'DARK_PURPLE': 0x71368A,
  'DARK_VIVID_PINK': 0xAD1457,
  'DARK_GOLD': 0xC27C0E,
  'DARK_ORANGE': 0xA84300,
  'DARK_RED': 0x992D22,
  'DARK_NAVY': 0x2C3E50,
  'SPECIAL_NAVY': 0x1D1E28
}

# Gets a randomised color from the list
bot.color_list = [c for c in bot.colors.values()]



badwordlist = ['fuck', 'shit', 'bitch']

strings = time.strftime("%H")
t = strings.split(',')
numbers = [int(x) for x in t]
print(numbers)



@bot.event
async def on_ready():
    global amounts
    try:
        with open('amounts.json') as f:
            amounts = json.load(f)
    except FileNotFoundError:
        print("Could not load amounts.json")
        amounts = {}



def convert(time):
    pos = ["s","m","h","d"]

    time_dict = {"s" : 1, "m" : 60, "h" : 3600 , "d" : 3600*24}

    unit = time[-1]

    if unit not in pos:
        return -1
    try:
        val = int(time[:-1])
    except:
        return -2


    return val * time_dict[unit]



''''
@bot.event
async def on_message(msg):
  await msg.delete()
'''


@bot.command(aliases=["changeprefix", "sp", "cp"])
@commands.has_guild_permissions(administrator=True)
async def setprefix(ctx, prefix):
    bot.command_prefix = prefix
    global das
    das = prefix
    await ctx.send(f"Bot prefix successfully changed to ``{prefix}``")


@setprefix.error
async def setprefix_error(ctx, error):
    if isinstance(error, commands.MissingPermissions):
        await ctx.send("Bruh you can't use this command, you dont have the perms to do this!")

        
'''
@bot.event
async def on_guild_join(guild):
  with open('prefixes.json', 'r') as f:
    prefixes = json
  prefixes[str(guild.id)] = '.'

  with open('prefixes.json', 'w') as f:
    json.dump(prefixes, f)

@bot.event
async def on_guild_remove(guild):
  with open('prefixes.json', 'r') as f:
    prefixes = json
  prefixes[str(guild.id)] = '.'

  prefixes.pop(str(guild.id))

  with open('prefixes.json', 'w') as f:
    json.dump(prefixes, f)

@bot.command()
async def setprefix(ctx, prefix):
  with open('prefixes.json', 'r') as f:
    prefixes = json.load(f)
  prefixes[str(ctx.guild.id)] = prefix

  with open('prefixes.json', 'w') as f:
    json.dump(prefixes, f)

'''














@bot.command(aliases=['bi', 'biner'])
async def binary(ctx, *,args):
  try:
    name = args
    api = 'https://some-random-api.ml/binary?text='+name
    json_data = requests.get(api).json()
    biner = json_data['binary']

    a = await ctx.send("**Calculating**.")
    await asyncio.sleep(0.4)
    await a.edit(content="**Found It!**")

    em = discord.Embed(
      title="Binary Code",
      description=f"From How A Calculated, The Binary Code Is :\n\n{biner}",
      color=discord.Color.blue()
    )

    await ctx.send(embed=em)

  except:
    a = await ctx.send("**Cannot Find What You Mean 0_0**")
    await asyncio.sleep(1)
    await a.edit("Please Try Again **With An ALPHABET Word**")








@bot.command()
async def lyrics(ctx,*,titel):
        try:
            
            api = 'https://some-random-api.ml/lyrics?title='+titel
            json_data = requests.get(api).json()
            song_titel = json_data['title']
            lyrics = json_data['lyrics']
            author = json_data['author']
            if len(lyrics) > 1024:
                mystbin_client = mystbin.Client()
                paste = await mystbin_client.post(lyrics)
                em = discord.Embed(description=f'The Lyrics Is More Than discord Character limt So I HAve Posted It On BIN \n [Click Me To See]({str(paste)})')
                await ctx.send(embed=em)
            else:
                em = discord.Embed(title = 'Lyrics For : ',description=f'{song_titel}',color=ctx.author.color)
                em.add_field(name='Author : ',value=f'{author}')
                em.add_field(name='Lyrics : ',value=f'{lyrics}', inline=False)
                em.set_footer(text=f"Requested by {ctx.author}", icon_url=ctx.author.avatar_url)
                await ctx.send(embed=em)
        except:
            await ctx.send('Cannot find anything')







#Beer
@bot.command()
@commands.cooldown(1, 10, commands.BucketType.user)
async def beer(ctx, member : discord.Member = None,*, reason = None):
    if member is None:
        await ctx.channel.send(f"{ctx.author.mention} party!! :tada::beer:")

    if member == ctx.bot.user:
        await ctx.channel.send("drinks beer with you :beers:")

    em = discord.Embed(title = "Beer Invitation :beer:", color = ctx.author.color)
    em.add_field(name = "Member:", value = f"{member.mention}")
    em.add_field(name=  "Inviter:", value = f"{ctx.author.mention}")
    if reason is not None:
        em.add_field(name = "Reason:", value = f"{reason}")
    msg = await ctx.send(content = f"{member.mention} to accept {ctx.author.mention}'s beer invite. React with beer to this embed!", embed = em)
    await msg.add_reaction(":beer:")

    def check(reaction, user):
        return user == member and str(reaction.emoji) == ":beer:"
        

    try:
        timeout=int(15.0)
        reaction, user = await bot.wait_for('reaction_add', timeout=timeout, check=check)

    except asyncio.TimeoutError:
        msg=(f"{member.mention} didn't accept the beer in time!")
        await ctx.channel.send(msg)

    else:
        successEmbed = discord.Embed(title = ":success: Beer Successful!", color = ctx.author.color, description = f"{member.name} and {ctx.author.name} are enjoing a lovely beer :beers:!").add_field(name = "Member:", value = f"{member.mention}").add_field(name=  "Inviter:", value = f"{ctx.author.mention}")
        return await msg.edit(embed = successEmbed, content = f"{member.mention} accepted the beer!")



@beer.error
async def mine_error(ctx, error):
    if isinstance(error, commands.CommandOnCooldown):
        msg = 'Geeko is tired of having to watch you make other people drunk. Try again in {:.2f} seconds so Geeko can calm down and not get angry.'.format(error.retry_after)
        embedVar = discord.Embed(title="Slow down there!", description= msg, color=0x00ff00)
        await ctx.channel.send(embed=embedVar)
    else:
        raise error



#Snipe
snipe_message_author = {}
snipe_message_content = {}

@bot.event
async def on_message_delete(message):
     snipe_message_author[message.channel.id] = message.author
     snipe_message_content[message.channel.id] = message.content




@bot.command(name = 'snipe')
async def snipe(ctx):
    channel = ctx.channel
    try: 
        em = discord.Embed(name = f"Last deleted message in #{channel.name}", description = snipe_message_content[channel.id])
        em.set_footer(text = f"This message was sent by {snipe_message_author[channel.id]}")
        await ctx.send(embed = em)
    except: 
        await ctx.send(f"There are no recently deleted messages in #{channel.name}")



    



#count
@bot.command()
async def count(ctx):
  message = await ctx.send("__**Counter**__: `0`")
  counter = 0
  while True:
    counter +=1
    await asyncio.sleep(1)
    await message.edit(content=f"**__Counter__**: `{counter}`")


#countdown
@bot.command()
async def countdown(ctx, amount):
  message = await ctx.send(f"__**Counter**__: `{amount}`")
  counter = amount
  amount = int
  while True:
    amount -= 1
    await asyncio.sleep(1)
    await message.edit(content=f"**__Counter__**: `{amount}`")






#Choose
@bot.command()
async def choose(ctx, *choices):

    if len(choices) < 2:
        await ctx.channel.send('Not enough choices to pick from')
    else:
        await ctx.channel.send(randchoice(choices))



#Search
@bot.command()
async def search(ctx, *text):
    if text == ():
        await ctx.channel.send("Google search [search terms]")
        return
    text = "+".join(text)
    await ctx.channel.send(f"https://www.google.com/search?q={text}&rlz=1C1CHZN_enCA924CA924&oq=s&aqs=chrome.0.69i59l2j69i57j46i199i291i433j69i61l2j69i60l2.231j0j7&sourceid=chrome&ie=UTF-8")




#Hug
@bot.command(no_pm=True, hidden=True)
@commands.cooldown(1, 10, commands.BucketType.user)
async def hug(ctx, user : discord.Member, intensity : int=1):
    name = " *" + user.name + "*"
    if intensity <= 0:
        msg = "(っ˘̩╭╮˘̩)っ" + name
    elif intensity <= 3:
        msg = "(っ´▽｀)っ" + name
    elif intensity <= 6:
        msg = "╰(*´︶`*)╯" + name
    elif intensity <= 9:
        msg = "(つ≧▽≦)つ" + name
    elif intensity >= 10:
        msg = "(づ￣ ³￣)づ" + name + " ⊂(´・ω・｀⊂)"
    await ctx.channel.send(msg)


@hug.error
async def mine_error(ctx, error):
    if isinstance(error, commands.BadArgument):
        await ctx.send('I could not find that member :cry:')


@hug.error
async def mine_error(ctx, error):
    if isinstance(error, commands.CommandOnCooldown):
        msg = 'Geeko is tired of having to watch you hug other people. Try again in {:.2f} seconds so Geeko can calm down and not get angry.'.format(error.retry_after)
        embedVar = discord.Embed(title="Slow down there", description= msg, color=0x00ff00)
        await ctx.channel.send(embed=embedVar)
    else:
        raise error





#Dictionary
@bot.command(aliases=["dict", "dictionary"])
async def define(ctx, term: str):
    async with aiohttp.ClientSession() as session:
        async with session.get(f"https://api.dictionaryapi.dev/api/v1/entries/en/{term}") as r:
            result = await r.json()
    try:
        data = result[0]['meaning']
        key = list(data.keys())[0]
    except KeyError:
        await ctx.channel.send("> Bruh did u even go to school properly? Next time u wanna find a word, spell it right next time!")
        return
    embed = discord.Embed()
    embed.title = f"definition of {term}"
    embed.add_field(name="Definition", value=data[key][0]['definition'])
    try:
        embed.add_field(name="Example", value=data[key][0]['example'])
    except KeyError:
        pass
    try:
        embed.add_field(name="Synonyms", value=data[key][0]['synonyms'])
    except KeyError:
        pass
        
    await ctx.channel.send(embed=embed)




''''
#Rock paper scissors
@bot.command(pass_context=True)
async def rps(ctx, choice : str):
    author = ctx.message.author
    rpsbot = {"rock" : ":moyai:",
       "paper": ":page_facing_up:",
       "scissors":":scissors:"}
    choice = choice.lower()
    if choice in rpsbot.keys():
        botchoice = randchoice(list(rpsbot.keys()))
        msgs = {
            "win": " You win {}!".format(author.mention),
            "square": " We're square {}!".format(author.mention),
            "lose": " You lose {}!".format(author.mention)
        }
        if choice == botchoice:
            await ctx.channel.send(rpsbot[botchoice] + msgs["square"])
        elif choice == "rock" and botchoice == "paper":
            await ctx.channel.send(rpsbot[botchoice] + msgs["lose"])
        elif choice == "rock" and botchoice == "scissors":
            await ctx.channel.send(rpsbot[botchoice] + msgs["win"])
        elif choice == "paper" and botchoice == "rock":
            await ctx.channel.send(rpsbot[botchoice] + msgs["win"])
        elif choice == "paper" and botchoice == "scissors":
            await ctx.channel.send(rpsbot[botchoice] + msgs["lose"])
        elif choice == "scissors" and botchoice == "rock":
            await ctx.channel.send(rpsbot[botchoice] + msgs["lose"])
        elif choice == "scissors" and botchoice == "paper":
            await ctx.channel.send(rpsbot[botchoice] + msgs["win"])
    else:
        await ctx.channel.send("Choose rock, paper or scissors.")
'''








@bot.command()
async def rrps(ctx, user: discord.Member):
    try: 
        def check(message) -> bool:
            return user == message.author
        await ctx.send(f"Okay! It\'s gonna be a game between {ctx.author} and {user}")
        await ctx.send(f"{user}, Reply with a ``yes`` or ``no`` to confirm your participation")
        
        message = await bot.wait_for("message", timeout = 20, check= check)
        print(message)
    except asyncio.TimeoutError:
        await ctx.send(f"OK u dun wanna have a game")
    else:
        if message.content == "no":
            await ctx.send("Alright let's just pretend that never happened")
        if message.content == "yes":
            await ctx.send("alright")
            player1 = ctx.author
            player2 = user
            await ctx.send("alright bros, DM me your choices, **ONLY WHEN I ASK FOR IT**, within 30 seconds")
            await player1.send("Choose now, ``rock`` or ``paper`` or ``scissors``?")
            try: 
                def player1_check(message) -> bool:
                    return player1 == message.author
                player1_choice = await client.wait_for("message", timeout = 30, check = player1_check)
                await player1.send(f"ok u chose {player1_choice.content}, I am now waiting for {player2} to choose")
            except asyncio.TimeoutError:
                await player1.send("OK u dont wanna play U LOSE")
                await ctx.send(f"{player1.mention} DIDNT REPLY SO HE IS A LOSER!, CONGRATS {player2.mention}, YOU WON!")
            else:
                try:
                    def player2_check(message) -> bool:
                        return player2 == message.author
                    await player2.send(f"Choose now, ``rock`` or ``paper`` or ``scissors``?")
                    player2_choice = await client.wait_for("message", timeout = 30, check = player2_check)
                    await player2.send(f"ok u chose {player2_choice.content} ")
                except asyncio.TimeoutError:
                        await ctx.send(f"{player2.mention} DIDNT REPLY SO HE IS A LOSER!, CONGRATS {player1.mention}, YOU WON!")
                        await player2.send("LOSER")
                else:
                    if player1_choice.content == player2_choice.content:
                        await ctx.send(f"ITS A TIE!!! {player1.mention} chose {player1_choice.content} and {player2.mention} chose {player2_choice.content}!!!")
                    if player1_choice == "rock":
                        if player2_choice.content == "scissors":
                            await ctx.send(f"GG! {player1.mention} chose {player1_choice.content}, which broke {player2.mention}'s {player2_choice.content}")
                        if player2_choice.content == "paper":
                            await ctx.send(f"GG! {player2.mention} chose {player2_choice.content}, which wrapped itself and defeated {player1.mention}'s {player1_choice.content}")
                    if player1_choice.content == "paper":
                        if player2_choice.content == "scissors":
                            await ctx.send(f"GG! {player2.mention}'s {player2_choice.content} cut {player1.mention}'s {player1_choice.content}!")
                        elif player2_choice.content == "rock":
                            await ctx.send(f"GG! {player2.mention} chose {player2_choice.content}, which wrapped itself and defeated {player1.mention}'s {player1_choice.content}")
                    elif player1_choice.content == "scissors":
                        if player2_choice.content == "rock":
                            await ctx.send(f"GG! {player2.mention} chose {player2_choice.content}, which CRUSHED {player1.mention}'s {player1_choice.content}")
                        elif player2_choice.content == "paper":
                            await ctx.send(f"GG! {player1.mention} chose scissors which cut up {player2.mention}'s papers!")


'''
@bot.event
async def on_message(self, message):
        # we do not want the bot to reply to itself
        if message.author.id == self.user.id:
            return

        if message.content.startswith('$guess'):
            await message.channel.send('Guess a number between 1 and 10.')

            def is_correct(m):
                return m.author == message.author and m.content.isdigit()

            answer = random.randint(1, 10)

            try:
                guess = await self.wait_for('message', check=is_correct, timeout=5.0)
            except asyncio.TimeoutError:
                return await message.channel.send('Sorry, you took too long it was {}.'.format(answer))

            if int(guess.content) == answer:
                await message.channel.send('You are right!')
            else:
                await message.channel.send('Oops. It is actually {}.'.format(answer))
'''










''''
@bot.command(aliases = ["remindme", "remind_me"])
@commands.bot_has_permissions(attach_files = True, embed_links = True)
async def reminder(self, ctx, time, *, reminder):
    print(time)
    print(reminder)
    user = ctx.message.author
    embed = discord.Embed(color=0x55a7f7, timestamp=datetime.utcnow())
    embed.set_footer(text="If you have any questions, suggestions or bug reports, please join our support Discord Server: link hidden", icon_url=f"{self.Bot.user.avatar_url}")
    seconds = 0
    if reminder is None:
        embed.add_field(name='Warning', value='Please specify what do you want me to remind you about.') 
    if time.lower().endswith("d"):
        seconds += int(time[:-1]) * 60 * 60 * 24
        counter = f"{seconds // 60 // 60 // 24} days"
    if time.lower().endswith("h"):
        seconds += int(time[:-1]) * 60 * 60
        counter = f"{seconds // 60 // 60} hours"
    elif time.lower().endswith("m"):
        seconds += int(time[:-1]) * 60
        counter = f"{seconds // 60} minutes"
    elif time.lower().endswith("s"):
        seconds += int(time[:-1])
        counter = f"{seconds} seconds"
    if seconds == 0:
        embed.add_field(name='Warning',
                        value='Please specify a proper duration, send `reminder_help` for more information.')
    elif seconds < 300:
        embed.add_field(name='Warning',
                        value='You have specified a too short duration!\nMinimum duration is 5 minutes.')
    elif seconds > 7776000:
        embed.add_field(name='Warning', value='You have specified a too long duration!\nMaximum duration is 90 days.')
    else:
        embed1 = discord.Embed(title="ArezCore Reminder :feather:", description = f"<:AzYes:784747456793280542> Alright, I will remind you about **{reminder}** in **{counter}.**" , color = discord.Color.green(), timestamp= ctx.message.created_at)
        await ctx.send(embed=embed1)
        await asyncio.sleep(seconds)
        embed2 = discord.Embed(title="ArezCore Reminder :feather:", description = f"Hey The {ctx.author.mention} :wave:, you asked me to remind you about **{reminder} {counter}** ago." , color = discord.Color.blurple(), timestamp= ctx.message.created_at)
        await ctx.send(embed2=embed2)
        return
    await ctx.send(embed=embed)
'''















#howgay
@bot.command(aliases = ['GAYRATE','Gayrate','gr'])
async def gayrate(ctx, member: discord.Member = None):
    if not member:
        member = ctx.author

    gaycount = random.randint(0,100)
    embed = discord.Embed(title = f"Let's see how gay {member.name} is... :rainbow_flag:", description = f"{member.name} is {gaycount}% gay!", color = discord.Color(0xff55ff))
    await ctx.send(embed = embed)



#simprate
@bot.command(aliases = ['SIMPRATE','Simprate','sr'])
async def simprate(ctx, member: discord.Member = None):
    if not member:
        member = ctx.author

    simprate = random.randint(0,100)
    embed = discord.Embed(title = f"Let's see how simp {member.name} is...", description = f"{member.name} is {simprate}% simp!", color = discord.Color(0xff55ff))
    await ctx.send(embed = embed)







#Slowmode
@bot.command(aliases = ["slowmodeon", "slowmodeset", "onslowmode"])
@commands.has_permissions(manage_channels=True)
async def slowmode(ctx, seconds: int):
  if seconds > 21600:
    await ctx.send('Number is too large. You can only have a maximum time of `21600` seconds (6 Hours)')
  else:
    await ctx.channel.edit(slowmode_delay=seconds)
    
    so = discord.Embed(color=ctx.author.color,
    title=f"Slowmode ``ON``", description= f"The slowmode of this channel is set to **{seconds} seconds!**")
    so.set_thumbnail(url=ctx.guild.icon_url)
  
    await ctx.send(embed=so)

@slowmode.error
async def slowmode_error(ctx, error):
    if isinstance(error, commands.MissingPermissions):
        await ctx.send("Bruh you can't use this command, you dont have the perms to do this!")



@bot.command(aliases = ["so", "removeslowmode", "offslowmode"])
@commands.has_permissions(manage_channels=True)
async def slowmodeoff(ctx):
    await ctx.channel.edit(slowmode_delay=0)

    so = discord.Embed(color=ctx.author.color,
    title=f"Slowmode ``OFF``", description= f"The slowmode of this channel is removed!")
    so.set_thumbnail(url=ctx.guild.icon_url)

    await ctx.send(embed=so)



@slowmodeoff.error
async def slowmodeoff_error(ctx, error):
    if isinstance(error, commands.MissingPermissions):
        await ctx.send("Bruh you can't use this command, you dont have the perms to do this!")

''''
#mute role creation
@bot.command()
async def createmute(ctx, namee):
  guild = ctx.guild
  await guild.create_role(name="muted")

@bot.command()
async def movemute(ctx, pos):
  guild = ctx.guild
  role = discord.utils.get(guild.roles,name="muted")
  try:
        await role.edit(position=int(pos))
        await ctx.send("Role moved.")
  except discord.Forbidden:
        await ctx.send("You do not have permission to do that")
  except discord.HTTPException:
        await ctx.send("Failed to move role")

@bot.command(pass_context=True)
async def muten(ctx, person : discord.Member, *, reason):
  guild = ctx.guild
  print(person)
  print(reason)
  await ctx.channel.send(f"{person} was muted for {reason}")
  await person.add_roles(discord.utils.get(guild.roles,name="muted"))
'''



#Lock
@bot.command()
@commands.has_permissions(manage_channels=True)
async def lock(ctx, channel : discord.TextChannel=None):
    channel = channel or ctx.channel
    overwrite = channel.overwrites_for(ctx.guild.default_role)
    overwrite.send_messages = False
    await channel.set_permissions(ctx.guild.default_role, overwrite=overwrite)
    embed = discord.Embed(title = '' , description = f'Locked the Channel {channel.mention}' , color = discord.Color.green())
    await ctx.send(embed=embed)

@lock.error
async def lock_error(ctx, error):
    if isinstance(error, commands.MissingPermissions):
        await ctx.send("Bruh you can't use this command, you dont have the perms to do this!")


#Unlock
@bot.command()
@commands.has_permissions(manage_channels=True)
async def unlock(ctx, channel : discord.TextChannel=None):
    channel = channel or ctx.channel
    overwrite = channel.overwrites_for(ctx.guild.default_role)
    overwrite.send_messages = True
    await channel.set_permissions(ctx.guild.default_role, overwrite=overwrite)
    embed = discord.Embed(title = '' , description = f'Unlocked the Channel {channel.mention}' , color = discord.Color.green())
    await ctx.send(embed=embed)


@unlock.error
async def unlock_error(ctx, error):
    if isinstance(error, commands.MissingPermissions):
        await ctx.send("Bruh you can't use this command, you dont have the perms to do this!")




@bot.command()
async def fakebump(ctx):
  embed = discord.Embed(title="DISBOARD: The Public Server List",url="https://disboard.org/", description=f"{ctx.author.mention},\nBump done :+1:\nCheck it on DISBOARD: https://disboard.org/", color=0x24b4b4)
  embed.set_image(url="https://disboard.org/images/bot-command-image-bump.png")
  await ctx.send(embed=embed)





@bot.command()
async def quote(ctx):
    results = requests.get("https://type.fit/api/quotes").json()
    numbelol = random.randint(1, 1500)
    content = discord.Embed(title=results[numbelol]["text"],description="",color = ctx.author.color)
    await ctx.send(embed=content)






















#Afk and afk off
@bot.command(aliases= ["afkset", "setafk"])
@commands.has_permissions(embed_links=True)
async def afk(ctx, mins: convert, *, reason):
    current_nick = ctx.author.nick
    await ctx.message.delete()
    afk1= discord.Embed(title= ":zzz: Member afk!", description= f"{ctx.author.mention} has gone afk!", color = ctx.author.color)
    afk1.set_thumbnail(url= ctx.author.avatar_url)
    afk1.add_field(name= "Afk for:", value= f"{mins} Minutes")
    afk1.add_field(name= "Afk message:", value= f"{reason}")
    afk1.set_footer(icon_url= ctx.guild.icon_url, text= f"{ctx.author.mention}")
    await ctx.send(embed=afk1)
    await ctx.author.edit(nick=f"[AFK] {ctx.author.nick}")

    counter = 0
    while counter <= int(mins):
        counter += 1
        await asyncio.sleep(60)

        if counter == int(mins):
            await ctx.author.edit(nick=current_nick)

            afk2= discord.Embed(title= ":wave: Member is no longer afk!", description= f"{ctx.author.mention} is no longer afk!", color = ctx.author.color)
            afk2.set_thumbnail(url= ctx.author.avatar_url)
            afk2.set_footer(icon_url= ctx.guild.icon_url, text= f"{ctx.author.mention}")
            await ctx.send(embed=afk2)
            break


@bot.command(aliases= ["afkremove", "removeafk"])
@commands.has_permissions(embed_links=True)
async def afkoff(ctx):
    await ctx.message.delete()

    afk= discord.Embed(title= ":wave: Member no longer afk!", description= f"{ctx.author.mention} is no longer afk!", color = ctx.author.color)
    afk.set_thumbnail(url= ctx.author.avatar_url)
    afk.set_footer(icon_url= ctx.guild.icon_url, text= f"{ctx.author.mention}")

    await ctx.send(embed=afk)
    await ctx.author.edit(nick=f"{ctx.author.name}")















#Rock Paper Scissors
@bot.command(aliases=["rockpaperscissors"])
@commands.cooldown(1, 10, commands.BucketType.user)
async def rps(ctx):
    outcomes = {
        "RP": "win",
        "RS": "loose",
        "RR": "draw",
        "PR": "loose",
        "PS": "win",
        "PP": "draw",
        "SP": "loose",
        "SR": "win",
        "SS": "draw"
    }
    await ctx.channel.send(
        "Let's play rock:rock:, paper :page_facing_up:, scissors :scissors:!\nType ur answer: R, P, or S, I don't cheat ||(unlike someone...)||"
    )

    def check(msg):
        return msg.author == ctx.author and msg.channel == ctx.channel and msg.content.upper(
        ) in ["R", "P", "S"]

    msg = await bot.wait_for("message", check=check)
    robot_choices = random.choice(["R", "P", "S"])
    choices = robot_choices + msg.content
    await ctx.channel.send(robot_choices)

    if outcomes[choices] == "loose":
        await ctx.channel.send(f"u {outcomes[choices]} sucker!")

    elif outcomes[choices] == "win":
        await ctx.channel.send(f"u {outcomes[choices]}, congats!")

    else:
        await ctx.channel.send(
            f"It's a {outcomes[choices]}, too bad, u won't get to brag")


@rps.error
async def mine_error(ctx, error):
    if isinstance(error, commands.CommandOnCooldown):
        msg = "Geeko doesn't feel like playing rock paper scissors right now. Try again in {:.2f} seconds!".format(error.retry_after)
        embedVar = discord.Embed(title="Slow down!", description= msg, color=0x00ff00)
        await ctx.channel.send(embed=embedVar)
    else:
        raise error




#High Low
@bot.command(aliases=["hl"])
@commands.cooldown(1, 10, commands.BucketType.user)
async def highlow(ctx):

    await ctx.channel.send(
        'Guess the number, is the number higher or lower than 50?')

    await ctx.channel.send('😁')

    robot_choices = random.choice(["higher", "lower"])
    print(robot_choices)
    msg = await bot.wait_for("message", check=check)
    await ctx.channel.send(robot_choices)
    if robot_choices == msg:
      await ctx.channel.send('you won I guess')
    elif robot_choices == msg:
      await ctx.channel.send('you won I guess')
    else:
      await ctx.channel.send('LOWESRERSERESERSER')


@highlow.error
async def mine_error(ctx, error):
    if isinstance(error, commands.CommandOnCooldown):
        msg = "Geeko doesn't feel like playing high low right now. Try again in {:.2f} seconds!".format(error.retry_after)
        embedVar = discord.Embed(title="Slow down!", description= msg, color=0x00ff00)
        await ctx.channel.send(embed=embedVar)
    else:
        raise error





@bot.command()
async def hohoho(ctx):
    await ctx.channel.send(
        'OH SHOOT, YOU HACKED INTO THE SECRET COMMAND!!!! ALL ARMED ELFS READY TO KILL!  :santa:'
    )





#Geekofeels
@bot.command(aliases=["gf"])
@commands.cooldown(1, 3, commands.BucketType.user)
async def geekofeels(ctx):
    if 5 == 5:
        l = random.randrange(0, 10)

        if l == 1:
            emotion = ':smile:'
            emotionWord = 'Generous and Great'
            print(l)

        elif l == 2:
            emotion = ':rage:'
            emotionWord = 'ANGRY AS HECK'
            print(l)

        elif l == 3:
            emotion = ':neutral_face:'
            emotionWord = 'okay'
        print(l)

        if l == 4:
            emotion = ':angry:'
            emotionWord = 'angry'
        print(l)

        if l == 5:
            emotion = ':tired_face:'
            emotionWord = 'tired'
        print(l)

        if l == 6:
            emotion = ':nerd:'
            emotionWord = 'like a nerd'
        print(l)

        if l == 7:
            emotion = ':rofl:'
            emotionWord = 'his ass being laughing off'
        print(l)

        if l == 8:
            emotion = ':worried: :poop: '
            emotionWord = 'worried cuz he about to poop in his pants'
        print(l)

        if l == 9:
            emotion = ':tickets: :moneybag: :money_mouth:'
            emotionWord = 'very happy because he just won the 30M jackpot!'
        print(l)

    embed = discord.Embed(
        title=f"How does Geeko Feel Right Now?",
        description=emotion + ' \n Geeko is feeling ' + emotionWord,
        color=discord.Color.blue())
    await ctx.send(embed=embed)

@geekofeels.error
async def mine_error(ctx, error):
    if isinstance(error, commands.CommandOnCooldown):
        msg = "If you keep asking for how Geeko feels, he's gonna lose his mind. Try again in {:.2f} seconds!".format(error.retry_after)
        embedVar = discord.Embed(title="Bruhhhh... Slow down!", description= msg, color=0x00ff00)
        await ctx.channel.send(embed=embedVar)
    else:
        raise error


'''
@bot.command()
async def emoteguess(ctx):
  emotepick = random.randrange[0,10]
  emotes = ['rofl',  ':+1:', ':angry:', ':innocent:', ':grinning:', ':smiley:', ':grin:', ':confused:, :alien:']
  await ctx.channel.send(emotes([emotepick]))
'''

@bot.command()
async def react(ctx):
    await ctx.channel.send('React to this message with')
    
@bot.command(pass_context=True)
async def checkreacts(ctx):
    msg1 = await ctx.channel.send("React to me!")
    custom_emoji = get(ctx.message.server.emojis, name="custom_emoji")
    reaction = await bot.wait_for_reaction(['\N{SMILE}', custom_emoji], msg1)
    await ctx.channel.send(f"You responded with {reaction.emoji}")











#Polls
@bot.command(aliases=["p"])
@commands.cooldown(1, 10, commands.BucketType.user)
async def poll(ctx, *, text):
    await ctx.channel.purge(limit=1)
    message = await ctx.send(text)
    for emoji in ('👍', '👎'):
        await message.add_reaction(emoji)


@bot.command()
async def create_poll(ctx, text, *emojis: discord.Emoji):
    msg = await ctx.send(text)
    for emoji in emojis:
        await msg.add_reaction(emoji)


@poll.error
async def mine_error(ctx, error):
    if isinstance(error, commands.CommandOnCooldown):
        msg = "Geeko doesn't like it when you keep creating polls, it just makes him mad. Try again in {:.2f} seconds!".format(error.retry_after)
        embedVar = discord.Embed(title="Bruhhhh... Slow down!", description= msg, color=0x00ff00)
        await ctx.channel.send(embed=embedVar)
    else:
        raise error




@bot.command(aliases=["p2"])
@commands.cooldown(1, 10, commands.BucketType.user)
async def poll2(ctx, *, text):
    await ctx.channel.purge(limit=1)
    message = await ctx.send(text)
    for emoji in ('👍', '❓', '👎'):
        await message.add_reaction(emoji)


@bot.command()
async def create_poll2(ctx, text, *emojis: discord.Emoji):
    msg = await ctx.send(text)
    for emoji in emojis:
        await msg.add_reaction(emoji)

@poll2.error
async def mine_error(ctx, error):
    if isinstance(error, commands.CommandOnCooldown):
        msg = "Geeko doesn't like it when you keep creating polls, it just makes him mad. Try again in {:.2f} seconds!".format(error.retry_after)
        embedVar = discord.Embed(title="Bruhhhh... Slow down!", description= msg, color=0x00ff00)
        await ctx.channel.send(embed=embedVar)
    else:
        raise error



@bot.command(aliases=["p3"])
@commands.cooldown(1, 10, commands.BucketType.user)
async def poll3(ctx, *, text):
    await ctx.channel.purge(limit=1)
    message = await ctx.send(text)
    for emoji in ('✔', '❔', '❌'):
        await message.add_reaction(emoji)


@bot.command()
@commands.cooldown(1, 10, commands.BucketType.user)
async def create_poll3(ctx, text, *emojis: discord.Emoji):
    msg = await ctx.send(text)
    for emoji in emojis:
        await msg.add_reaction(emoji)


@poll3.error
async def mine_error(ctx, error):
    if isinstance(error, commands.CommandOnCooldown):
        msg = "Geeko doesn't like it when you keep creating polls, it just makes him mad. Try again in {:.2f} seconds!".format(error.retry_after)
        embedVar = discord.Embed(title="Bruhhhh... Slow down!", description= msg, color=0x00ff00)
        await ctx.channel.send(embed=embedVar)
    else:
        raise error



@bot.command(aliases=["p4"])
@commands.cooldown(1, 10, commands.BucketType.user)
async def poll4(ctx, *, text):
    await ctx.channel.purge(limit=1)
    message = await ctx.send(text)
    for emoji in ('1️⃣', '2️⃣'):
        await message.add_reaction(emoji)


@bot.command()
@commands.cooldown(1, 10, commands.BucketType.user)
async def create_poll4(ctx, text, *emojis: discord.Emoji):
    msg = await ctx.send(text)
    for emoji in emojis:
        await msg.add_reaction(emoji)

@poll4.error
async def mine_error(ctx, error):
    if isinstance(error, commands.CommandOnCooldown):
        msg = "Geeko doesn't like it when you keep creating polls, it just makes him mad. Try again in {:.2f} seconds!".format(error.retry_after)
        embedVar = discord.Embed(title="Bruhhhh... Slow down!", description= msg, color=0x00ff00)
        await ctx.channel.send(embed=embedVar)
    else:
        raise error





@bot.command(aliases=["p5"])
@commands.cooldown(1, 10, commands.BucketType.user)
async def poll5(ctx, *, text):
    await ctx.channel.purge(limit=1)
    message = await ctx.send(text)
    for emoji in ('1️⃣', '2️⃣', '3️⃣'):
        await message.add_reaction(emoji)


@bot.command()
@commands.cooldown(1, 10, commands.BucketType.user)
async def create_poll5(ctx, text, *emojis: discord.Emoji):
    msg = await ctx.send(text)
    for emoji in emojis:
        await msg.add_reaction(emoji)

@poll5.error
async def mine_error(ctx, error):
    if isinstance(error, commands.CommandOnCooldown):
        msg = "Geeko doesn't like it when you keep creating polls, it just makes him mad. Try again in {:.2f} seconds!".format(error.retry_after)
        embedVar = discord.Embed(title="Bruhhhh... Slow down!", description= msg, color=0x00ff00)
        await ctx.channel.send(embed=embedVar)
    else:
        raise error




#Say...
@bot.command()
@commands.cooldown(1, 5, commands.BucketType.user)
async def say(ctx, *, text):
    await ctx.channel.purge(limit=1)
    message = await ctx.send(text)

@say.error
async def mine_error(ctx, error):
    if isinstance(error, commands.CommandOnCooldown):
        msg = "Geeko doesn't like it when you keep creating polls, it just makes him mad. Try again in {:.2f} seconds!".format(error.retry_after)
        embedVar = discord.Embed(title="Bruhhhh... Slow down!", description= msg, color=0x00ff00)
        await ctx.channel.send(embed=embedVar)
    else:
        raise error




#Send someone a DM
@bot.command()
@commands.cooldown(1, 10, commands.BucketType.user)
async def dm(ctx, user: discord.User, *, message=None):
    await ctx.channel.purge(limit=1)
    if message == None:
        await ctx.send('u need to put a message dummy')
    else:
        await user.send(message)
        await ctx.channel.send("Message sent to @ %s" % (user))

@dm.error
async def mine_error(ctx, error):
    if isinstance(error, commands.CommandOnCooldown):
        msg = "People don't like it when you keep dming them, it just makes them mad. Try again in {:.2f} seconds!".format(error.retry_after)
        embedVar = discord.Embed(title="Slow down there!", description= msg, color=0x00ff00)
        await ctx.channel.send(embed=embedVar)
    else:
        raise error


@bot.command(aliases=["sl"])
@commands.cooldown(1, 10, commands.BucketType.user)
async def sendlulw(ctx, user: discord.User):
    await ctx.channel.purge(limit=1)
    await user.send(
        'https://cdn.discordapp.com/attachments/801130928214769669/802351816234762301/kekw-emote.png'
    )
    await ctx.channel.send("u just sent a little 'thing' to @ %s" % (user))


@sendlulw.error
async def mine_error(ctx, error):
    if isinstance(error, commands.CommandOnCooldown):
        msg = "People don't like it when you keep sending them kekws, it just makes them mad. Try again in {:.2f} seconds!".format(error.retry_after)
        embedVar = discord.Embed(title="Slow down there!", description= msg, color=0x00ff00)
        await ctx.channel.send(embed=embedVar)
    else:
        raise error



#Roasts
@bot.command()
@commands.cooldown(1, 5, commands.BucketType.user)
async def roast(ctx):
    statement = random.randrange(1, 14)
    if statement == 2:
        roaststatement = 'I really do wonder where you were born, I do think that you were born on a highway because thats where most accidents happen'
    if statement == 3:
        roaststatement = 'ur the reason God created the middle finger.'
    elif statement == 4:
        roaststatement = "ur so annoying that you made a happy meal sad"
    elif statement == 5:
        roaststatement = 'I’m not a nerd, I’m just smarter than you.'
    elif statement == 6:
        roaststatement = "ur so short, you can do backflips under your bed"
    elif statement == 7:
        roaststatement = "ur so dumb that you don't even have a life"
    elif statement == 8:
        roaststatement = "Of course I’m talking like an idiot… how else could you understand me?"
    elif statement == 9:
        roaststatement = 'ur so dumb that you cant even tell apart from a computer and a laptop'
    elif statement == 10:
        roaststatement = 'The only way you would ever get hurt during an activity is if the TV exploded'
    elif statement == 11:
        roaststatement = 'ur so ugly, people don’t even know which side your head is even on'
    elif statement == 12:
        roaststatement = 'ur so short, when it rains ur always the last to know'
    elif statement == 13:
        roaststatement = "You're so dumb, you can't even read an audio book"
    await ctx.channel.send(roaststatement)

@roast.error
async def mine_error(ctx, error):
    if isinstance(error, commands.CommandOnCooldown):
        msg = "Stop generating roasts so fast. Try again in {:.2f} seconds!".format(error.retry_after)
        embedVar = discord.Embed(title="Slow down there normie!", description= msg, color=0x00ff00)
        await ctx.channel.send(embed=embedVar)
    else:
        raise error



#Fun facts
@bot.command(aliases=["funfact"])
@commands.cooldown(1, 10, commands.BucketType.user)
async def fact(ctx):
    facts = random.randrange(1, 31)
    if facts == 2:
        funfacts = 'People can walk and talk'
    if facts == 3:
        funfacts = 'Hunting unicorns is legal in Michigan'
    elif facts == 4:
        funfacts = "Someone actually paid $10,000 for invisible artwork"
    elif facts == 5:
        funfacts = 'Vending machines are bigger threats to humanity than sharks'
    elif facts == 6:
        funfacts = "There's an American town with a population of one"
    elif facts == 7:
        funfacts = "Lobsters communicate with their bladders"
    elif facts == 8:
        funfacts = "Carrots can turn u orange"
    elif facts == 9:
        funfacts = 'Pineapple works as a natural meat tenderizer'
    elif facts == 10:
        funfacts = 'Humans are the only animals that blush'
    elif facts == 11:
        funfacts = 'The wood frog can hold its pee for up to eight months'
    elif facts == 12:
        funfacts = 'You lose up to 30 percent of your taste buds during flight'
    elif facts == 13:
        funfacts = "The M's in M&Ms stand for Mars and Murrie"
    elif facts == 14:
        funfacts = "The human body literally glows"
    elif facts == 15:
        funfacts = "Copper door knobs are self-disinfecting"
    elif facts == 16:
        funfacts = "Cotton candy was invented by a dentist"
    elif facts == 17:
        funfacts = "Chewing gum boosts concentration"
    elif facts == 18:
        funfacts = "Space smells like seared steak"
    elif facts == 19:
        funfacts = "The total weight of ants on earth once equaled the total weight of people"
    elif facts == 20:
        funfacts = "A dozen bodies were once found in Benjamin Franklin's basement"
    elif facts == 21:
        funfacts = "A pharaoh once lathered his slaves in honey to keep bugs away from him"
    elif facts == 22:
        funfacts = "Some people have an extra bone in their knee"
    elif facts == 23:
        funfacts = "Pringles aren't actually potato chips"
    elif facts == 24:
        funfacts = "There's a giant fish with a transparent head"
    elif facts == 25:
        funfacts = "Water makes different pouring sounds depending on its temperature"
    elif facts == 26:
        funfacts = "Most laughter isn't because things are funny"
    elif facts == 27:
        funfacts = "One man has saved more than 200 people from suicide"
    elif facts == 28:
        funfacts = "Our European ancestors were cannibals"
    elif facts == 29:
        funfacts = "Riding a roller coaster could help you pass a kidney rock"
    elif facts == 30:
        funfacts = "Thomas Edison didn't actually create the lightbulb, he just patented it (HE IS LOSER)"
    await ctx.channel.send(funfacts)

@fact.error
async def mine_error(ctx, error):
    if isinstance(error, commands.CommandOnCooldown):
        msg = "Stop generating fun facts so fast. Try again in {:.2f} seconds!".format(error.retry_after)
        embedVar = discord.Embed(title="Slow down there normie!", description= msg, color=0x00ff00)
        await ctx.channel.send(embed=embedVar)
    else:
        raise error



#Playing status
@bot.event
async def on_ready():
    activity = discord.Game(name="$help", type=3)
    await bot.change_presence(status=discord.Status.online, activity=activity)
    print("Bot is ready...")



#Delete messages
@bot.command(aliases = ["clear"])
@commands.has_permissions(manage_messages=True)
async def delete(ctx, amount):
    if amount == 'all':
        await ctx.channel.purge()
    if amount == 'max':
        await ctx.channel.purge()
    else:
        await ctx.channel.purge(limit=int(amount) + 1)
        await ctx.channel.send(f'Deleted {amount} messages', delete_after=3.0)


@delete.error
async def delete_error(ctx, error):
    if isinstance(error, commands.MissingPermissions):
        await ctx.send("Bruh you dont have to proper permissions to use this command!")


''''
intents.members= True

#Welcome messages
@bot.event
async def on_member_join(member):
    inviter = await tracker.fetch_inviter(member) 
    data = await bot.invites.find(inviter.id)
    if data is None:
        data = {"_id": inviter.id, "count": 0, "userInvited": []}
    data["count"] += 1
    data["usersInvited"].append(member.id)
    await bot.invites.upsert(data)

    channel = bot.get_channel(801130927534637115)
    embed = discord.Embed(
        title=f"Welcome {member.display_name}",
        description=f"Invited by: {inviter.mention}\nInvites: {data['count']}",
        timestamp=member.joined_at
    )
    embed.set_thumbnail(url=member.avatar_url)
    embed.set_footer(text=member.guild.name, icon_url=member.guild.icon_url)
    await channel.send(embed=embed)
'''




@bot.command()
async def hi(ctx):
  message = await ctx.send("Hi there")
  await asyncio.sleep(5)
  await message.edit(content=f"{ctx.author.mention}https://tenor.com/view/cant-trust-anybody-bird-turn-the-picture-upside-down-rick-rolled-rick-astley-gif-17818758")
  await asyncio.sleep(8)
  await message.edit(content="Get rickrolled stoopiddd")
  await asyncio.sleep(3)
  await message.edit(content="HAHAHHAHAHAHHAAHHAHAHAHAHHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHHAHAHAHHAHAHAHHAAHHAHAHAHAHHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHHAHAHAHHAHAHAHHAAHHAHAHAHAHHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHHAHAHAHHAHAHAHHAAHHAHAHAHAHHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHHAHAHAHHAHAHAHHAAHHAHAHAHAHHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHHAHAHAHHAHAHAHHAAHHAHAHAHAHHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHHAHAHAHHAHAHAHHAAHHAHAHAHAHHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHHAHAHAHHAHAHAHHAAHHAHAHAHAHHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHHAHAHAHHAHAHAHHAAHHAHAHAHAHHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHHAHAHAHHAHAHAHHAAHHAHAHAHAHHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHHAHAHAHHAHAHAHHAAHHAHAHAHAHHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHHAHAHAHHAHAHAHHAAHHAHAHAHAHHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHHAHAHAHHAHAHAHHAAHHAHAHAHAHHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHHAHAHAHHAHAHAHHAAHHAHAHAHAHHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHHAHAHAHHAHAHAHHAAHHAHAHAHAHHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHHAHAHAHHAHAHAHHAAHHAHAHAHAHHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHHAHAHAHHAHAHAHHAAHHAHAHAHAHHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHHAHAHAHHAHAHAHHAAHHAHAHAHAHHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHHAHAHAHHAHAHAHHAAHHAHAHAHAHHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHHAHAHAHHAHAHAHHAAHHAHAHAHAHHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHHAHAHAHHAHAHAHHAAHHAHAHAHAHHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHHAHAHAHHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHHAHAHAHHAHAHAHHAAHHAHAHAHAHHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHHAHAHAHHAHAHAHHAAHHAHAHAHAHHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHHAHAHAHHAHAHAHHAAHHAHAHAHAHHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHHAHAHAHHAHAHAHHAAHHAHAHAHAHHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHHAHAHAHHAHAHAHHAAHHAHAHAHAHHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHHAHAHAHHAHAHAHHAAHHAHAHAHAHHAHAHAHAHAHAHAHAHAHHAHAHAHAHHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHHAHAHAHHAHAHAHHAAHHAHAHAHAHHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHHAHAHAHHAHAHAHHAAHHAHAHAHAHHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHHAHAHAHHAHAHAHHAAHHAHAHAHAHHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHHAHAHAHHAHAHAHHAAHHAHAHAHAHHAHAHAHAHAHAHAHAHAHAHAHAHAHHAHAHAHAHAHA")
  await asyncio.sleep(3)
  await message.edit(content="Hi there")



#Member Info
@bot.command(aliases = ["userinfo", "aboutuser","mi"])
async def memberinfo(ctx, member : discord.Member = None):
    member = ctx.author if not member else member
    roles = [role for role in member.roles]
    embed = discord.Embed(colour=member.colour, timestamp=ctx.message.created_at)
    embed.set_author(name=f"User info - {member}")
    embed.set_thumbnail(url=member.avatar_url)
    embed.set_footer(text=f"Requested by {ctx.author}", icon_url=ctx.author.avatar_url)
    embed.add_field(name="ID: ", value=member.id, inline=True)
    embed.add_field(name="Created account at: ", value=member.created_at.strftime("%a, %d %#B %Y, %I:%M %p UTC"))
    embed.add_field(name="Joined server at: ", value=member.joined_at.strftime("%a, %d %#B %Y, %I:%M %p UTC"))
    embed.add_field(name=f"Roles ({len(roles)})", value=" ".join([role.mention for role in roles]), inline=True)
    embed.add_field(name="Top role:", value=member.top_role.mention, inline=True)
    embed.add_field(name="Bot?", value=member.bot, inline=True)

    await ctx.send(embed=embed)





















#Some fun stuff


#Slap
@bot.command()
@commands.cooldown(1, 10, commands.BucketType.user)
async def slap(ctx, members: commands.Greedy[discord.Member],
               *,
               reason='no reason'):
    slapped = ", ".join(x.name for x in members)
    await ctx.send('{} just got slapped for {}'.format(slapped, reason))

@slap.error
async def mine_error(ctx, error):
    if isinstance(error, commands.CommandOnCooldown):
        msg = "Stop slapping people so fast, it's not really nice. Try again in {:.2f} seconds!".format(error.retry_after)
        embedVar = discord.Embed(title="Slow down there fast slapper!", description= msg, color=0x00ff00)
        await ctx.channel.send(embed=embedVar)
    else:
        raise error

#Punch
@bot.command()
@commands.cooldown(1, 10, commands.BucketType.user)
async def punch(ctx,
                members: commands.Greedy[discord.Member],
                *,
                reason='no reason'):
    punch = ", ".join(x.name for x in members)
    await ctx.send('{} just got punched for {}'.format(punch, reason))

@punch.error
async def mine_error(ctx, error):
    if isinstance(error, commands.CommandOnCooldown):
        msg = "Stop punching people so fast, it's not very nice. Try again in {:.2f} seconds!".format(error.retry_after)
        embedVar = discord.Embed(title="Slow down there fast puncher!", description= msg, color=0x00ff00)
        await ctx.channel.send(embed=embedVar)
    else:
        raise error


#Killed
@bot.command()
@commands.cooldown(1, 10, commands.BucketType.user)
async def kill(ctx,
               members: commands.Greedy[discord.Member],
               *,
               reason='no reason'):
    killed = ", ".join(x.name for x in members)
    await ctx.send('{} just got killed for {}'.format(killed, reason))

@kill.error
async def mine_error(ctx, error):
    if isinstance(error, commands.CommandOnCooldown):
        msg = "Stop killing people so fast, it's not very nice. Try again in {:.2f} seconds!".format(error.retry_after)
        embedVar = discord.Embed(title="Slow down there killer!", description= msg, color=0x00ff00)
        await ctx.channel.send(embed=embedVar)
    else:
        raise error





















#check
def check(author):
    def inner_check(message):
        return message.author == author and message.content == "Hello"
        

    return inner_check


#battle
@bot.command()
@commands.cooldown(1, 20, commands.BucketType.user)
async def battle(ctx):
    global wordcheck
    wordcheck = False
    MobNumber = random.randrange(0, 8)
    if MobNumber == 1:
        MobType = 'Goblin'

    elif MobNumber == 2:
        MobType = 'Coin Monster'

    elif MobNumber == 3:
        MobType = 'ogre'

    elif MobNumber == 4:
        MobType = 'drunk man'

    elif MobNumber == 5:
        MobType = 'monster'

    elif MobNumber == 6:
        MobType = 'dragon'

    elif MobNumber == 7:
        MobType = 'ghost :ghost:'

    elif MobNumber == 8:
        MobType = 'zombie'

    await ctx.channel.send(f'{ctx.author.mention} you encountered a {MobType}!')

    eventnumber = random.randrange(0, 8)
    if eventnumber == 1:
        event = f'you threw ur sword at it and missed, then the {MobType} killed u, better luck next time. :crossed_swords: '

    elif eventnumber == 2:
        event = f'you kicked it in the guts, and then punched it in the head, before you know it, you beat up the {MobType} :smile: !'

    elif eventnumber == 3:
        event = f'you fought and fought and fought... one hour into the fight, the {MobType} cut off your hand and u lost the fight! sucks to be u. :drop_of_blood: :cry:'

    elif eventnumber == 4:
        event = 'Before you started fighting, you got out your sword and accidentally stabbed yourself in the stomach! better luck next time! :sob:'

    elif eventnumber == 5:
        event = f'With ur big brainz and muscules, u stole the {MobType}s sniper and one shot it! :gun: '

    elif eventnumber == 6:
        event = f'You beat up the {MobType} and almost died :relieved: ... hehehe lol but u also lost ur heart and had to pay 100 bucks for hospital fees as well lmao.'

    elif eventnumber == 7:
        event = f'When u first stepped into the forest and saw the {MobType}, you quickly stabbed it with ur 5cm sword and won! Noice! :partying_face:'
    

    WordNeededNum = random.randrange(0, 5)
    a = True
    if WordNeededNum == 1:
            move = 'defend'
            await ctx.channel.send(f'{ctx.author.mention} Type {move}!')
            try:
              msg = await bot.wait_for('message', timeout=10.0, check=check)
              if msg.content == move:
                await ctx.channel.send(f"{ctx.author.mention} {event}")    
                await ctx.channel.send("Please wait 20 seconds before fighting another monster!")                 
              elif not msg.content == move:
                await ctx.send(f'{ctx.author.mention} Lol, you didn\'t type it right and ended up losing the fight, you lost $500! OOF')
            except asyncio.TimeoutError:
              await ctx.send(f'{ctx.author.mention} You didn\'t answer in time, please be quicker next time! You lost the battle and lost $500')
              await ctx.channel.send("Please wait 20 seconds before fighting another monster!")    
            return
            




    elif WordNeededNum == 2:
            move = 'attack'
            await ctx.channel.send(f'Type {move}')
            try:
              msg = await bot.wait_for('message', timeout=10.0, check=check)
              if msg.content == move:
                await ctx.channel.send(f"{ctx.author.mention} {event}")  
              elif not msg.content == move:
                await ctx.send(f'{ctx.author.mention} Lol, you didn\'t type it right and ended up losing the fight, you lost $500! OOF')            
            except asyncio.TimeoutError:
              await ctx.send(f'{ctx.author.mention} You didn\'t answer in time, please be quicker next time! You lost the battle and lost $500')
              await ctx.channel.send("Please wait 20 seconds before fighting another monster!")    
            return

            



    elif WordNeededNum == 3:
            move = 'charge'
            await ctx.channel.send(f'Type {move}')
            try:
              msg = await bot.wait_for('message', timeout=10.0, check=check)
              if msg.content == move:
                await ctx.channel.send(f"{ctx.author.mention} {event}")
              elif not msg.content == move:
                await ctx.send(f'{ctx.author.mention} Lol, you didn\'t type it right and ended up losing the fight, you lost $500! OOF')
              await ctx.channel.send("Please wait 20 seconds before fighting another monster!")
            except asyncio.TimeoutError:
              await ctx.send(f'{ctx.author.mention} You didn\'t answer in time, please be quicker next time! You lost the battle and lost $500')
              await ctx.channel.send("Please wait 20 seconds before fighting another monster!")    
            return




    elif WordNeededNum == 4:
            move = 'nooooo'
            await ctx.channel.send(f'Type {move}')
            try:
              msg = await bot.wait_for('message', timeout=10.0, check=check)
              if msg.content == move:
                await ctx.channel.send(f"{ctx.author.mention} {event}")       
                await ctx.channel.send("Please wait 20 seconds before fighting another monster!")  
              elif not msg.content == move:
                await ctx.send(f'{ctx.author.mention} Lol, you didn\'t type it right and ended up losing the fight, you lost $500! OOF')         
            except asyncio.TimeoutError:
              await ctx.send(f'{ctx.author.mention} You didn\'t answer in time, please be quicker next time! You lost the battle and lost $500')
              await ctx.channel.send("Please wait 20 seconds before fighting another monster!")    
            return
    await ctx.channel.send(f'{event}')

    

@battle.error
async def mine_error(ctx, error):
    if isinstance(error, commands.CommandOnCooldown):
        msg = "The forest seems empty of random creatures right now. Try again in {:.2f} seconds!".format(error.retry_after)
        embedVar = discord.Embed(title="The forest seems empty right now", description= msg, color=0x00ff00)
        await ctx.channel.send(embed=embedVar)
    else:
        raise error



#Currency
@bot.command(pass_context=True)
async def bal(ctx):
    id = str(ctx.message.author.id)

    await ctx.send(f"{ctx.author.mention} You have {amounts[id]}")


@bot.command(pass_context=True)
@commands.cooldown(1, 10, commands.BucketType.user)
async def send(ctx, other: discord.Member, amount: int):
    primary_id = str(ctx.message.author.id)
    other_id = str(other.id)

    if amounts[primary_id] < amount:
        await ctx.send(f"{ctx.author.mention} You cannot afford this transaction!")
    else:
        amounts[primary_id] -= amount
        amounts[other_id] += amount
        await ctx.send(f"{ctx.author.mention} Transaction complete!")
    _save()

@send.error
async def mine_error(ctx, error):
    if isinstance(error, commands.CommandOnCooldown):
        msg = "Bruh why u giving people so much money so fast?. Try again in {:.2f} seconds!".format(error.retry_after)
        embedVar = discord.Embed(title="Slow down there bro", description= msg, color=0x00ff00)
        await ctx.channel.send(embed=embedVar)
    else:
        raise error


#Hack
@bot.command()
@commands.cooldown(1, 20, commands.BucketType.user)
async def hack(ctx):
    numbera = random.randrange(0, 4)
    if numbera == 1:
        corp = 'BruhPocalypse Warner.Corp'
    elif numbera == 2:
        corp = 'Alien Corp'
    elif numbera == 3:
        corp = 'One Buck Money Management.Corp'
    await ctx.channel.send(f"{ctx.author.mention} You're trying to hack into {corp}")

@hack.error
async def mine_error(ctx, error):
    if isinstance(error, commands.CommandOnCooldown):
        msg = "Stop hacking people so fast, ur mommy gonna find out and kill u. Try again in {:.2f} seconds!".format(error.retry_after)
        embedVar = discord.Embed(title="Stop hacking so fast", description= msg, color=0x00ff00)
        await ctx.channel.send(embed=embedVar)
    else:
        raise error

''''
@bot.event
async def on_message(message):
    if 'FOO' in message.content:
        print('Keyword found in message')
'''

@bot.command()
@commands.cooldown(1, 30, commands.BucketType.user)
async def beg(ctx):
    global amounts
    money = random.randrange(200)
    await ctx.send(f"WOAH, {ctx.author.mention}, YOU JUST GOT {money} COINS!!."
                   )
    amounts[id] += money

    with open("amounts.json", "w") as f:
        json.write(amounts, f)
        f.close()
    print(json.dumps(amounts, indent=4, sort_keys=True))
    print(amounts[id])
    #print(json.dumps(person_dict, indent = 4, sort_keys=True))

@beg.error
async def mine_error(ctx, error):
    if isinstance(error, commands.CommandOnCooldown):
        msg = "Stop begging for money, that makes the donators want to hate u. Try again in {:.2f} seconds!".format(error.retry_after)
        embedVar = discord.Embed(title="No one wants to donate money to u", description= msg, color=0x00ff00)
        await ctx.channel.send(embed=embedVar)
    else:
        raise error


#Find
@bot.command()
@commands.cooldown(1, 20, commands.BucketType.user)
async def find(ctx):
    number = random.randrange(0, 4)
    if number == 1:
        place = "Some rando's gave you 150 coins"
        await ctx.channel.send("%d" % (place))
    elif number == 2:
        place = "You searched a car and didn't know someone was in there so he ran u over and u payed 500 bucks for hospital fees lol sucker"
        await ctx.channel.send("%d" % (place))
    elif number == 3:
        place = 'You searched ur bed and found 4393 bucks! Noice'
        await ctx.channel.send("%d" % (place))

@find.error
async def mine_error(ctx, error):
    if isinstance(error, commands.CommandOnCooldown):
        msg = "Stop trying to search for money, the place is already picked gone from people like u. Try again in {:.2f} seconds!".format(error.retry_after)
        embedVar = discord.Embed(title="Place picked clean", description= msg, color=0x00ff00)
        await ctx.channel.send(embed=embedVar)
    else:
        raise error


@bot.command()
@commands.cooldown(1, 20, commands.BucketType.user)
async def invest(ctx):
    await ctx.channel.send(
        'Do $Investplus a stock. You can pick the "Meme Economy", "One Buck Corp", "Alien Corp", "Edgy Inc", "ScreenTime times" or  "Commentary Corp"'
    )

@invest.error
async def mine_error(ctx, error):
    if isinstance(error, commands.CommandOnCooldown):
        msg = "Stop investing in sketchy stocks, it will make u poor (or rich). Try again in {:.2f} seconds!".format(error.retry_after)
        embedVar = discord.Embed(title="Stop investing so fast!", description= msg, color=0x00ff00)
        await ctx.channel.send(embed=embedVar)
    else:
        raise error


''''
#invest meme
@bot.command()
async def investmeme(ctx):

  memeprice = random.ranrange(2000,6000)
  await ctx.channel.send('Thank you for choosing meme economy the command 2 buy is $buymeme . todays stock price is %d' % (memeprice))
  if msg.startswith('$buymeme'):
    
     
  
    pass
'''

#Mine
@bot.command()
@commands.cooldown(1, 40, commands.BucketType.user)
async def mine(ctx):
  minekey = random.randrange(0,1000)
  minereal = str(minekey)
  await ctx.channel.send(f'{ctx.author.mention} noice you just found {minereal} coins!')

@mine.error
async def mine_error(ctx, error):
    if isinstance(error, commands.CommandOnCooldown):
        msg = "Stop trying to mine so fast, u might crush urself under some rocks!. Try again in {:.2f} seconds!".format(error.retry_after)
        embedVar = discord.Embed(title="Slow down there!", description= msg, color=0x00ff00)
        await ctx.channel.send(embed=embedVar)
    else:
        raise error


def _save():
    with open('amounts.json', 'w+') as f:
        json.dump(amounts, f)


@bot.command()
async def save():
    _save()




























#Music
@bot.command()
async def play(ctx, url : str):
    guild = ctx.guild
    song_there = os.path.isfile("song.mp3")
    await ctx.channel.send('Music is loading...')
    try:
        if song_there:
            os.remove("song.mp3")
    except PermissionError:
        await ctx.send("Wait for the current playing music to end or use the 'stop' command")
        return

    voiceChannel = ctx.author.voice.channel
    await voiceChannel.connect()
    voice = discord.utils.get(client.voice_clients, guild=ctx.guild)

    ydl_opts = {
        'format': 'bestaudio/best',
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
    }
    with youtube_dl.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])
    for file in os.listdir("./"):
        if file.endswith(".mp3"):
            os.rename(file, "song.mp3")
    voice_client: discord.VoiceClient = discord.utils.get(
        bot.voice_clients, guild=guild)
    audio_source = discord.FFmpegPCMAudio('song.mp3')
    if not voice_client.is_playing():
        voice_client.play(audio_source, after=None)



@bot.command()
async def join(ctx):
    channel = ctx.author.voice.channel
    await channel.connect()
    await ctx.send('Joined voice channel') 


@bot.command()
async def leave(ctx):
    await ctx.voice_client.disconnect()
    await ctx.send('Left voice channel')






'''
@bot.command()
async def leave(ctx):
    voice = discord.utils.get(client.voice_clients, guild=ctx.guild)
    if voice.is_connected():
        await voice.disconnect()
    else:
        await ctx.send("The bot is not connected to a voice channel.")

@bot.command()
async def pause(ctx):
    voice = discord.utils.get(client.voice_clients, guild=ctx.guild)
    if voice.is_playing():
        voice.pause()
    else:
        await ctx.send("Currently no audio is playing.")

@bot.command()
async def resume(ctx):
    voice = discord.utils.get(client.voice_clients, guild=ctx.guild)
    if voice.is_paused():
        voice.resume()
    else:
        await ctx.send("The audio is not paused.")

@bot.command()
async def stop(ctx):
    voice = discord.utils.get(client.voice_clients, guild=ctx.guild)
    voice.stop()



'''


'''
@bot.command(pass_context=True)
async def play(ctx):
    guild = ctx.guild
    channel = ctx.author.voice.channel
    await channel.connect()
    voice_client: discord.VoiceClient = discord.utils.get(
        bot.voice_clients, guild=guild)
    audio_source = discord.FFmpegPCMAudio('song.mp3')
    await ctx.send(f'{ctx.author.mention} get rickrolled sucka!')
    if not voice_client.is_playing():
        voice_client.play(audio_source, after=None)

'''












''''
#Swear filter
@bot.command()
@commands.has_permissions(administrator=True)
async def addfilter(ctx, *, wordsentance):
  lellist.append(wordsentance)

#swear filter
@bot.event
async def on_message(message):
  #this line is needed down<><>
    await bot.process_commands(message)
    x = message.content
    u = x.read.lower()
    e = 0
    l = len(lellist)
    print(lellist)
    while e <= len(lellist):  
      kek = lellist[e]
      if lellist[e] in u:
        await message.channel.purge(1)
        print('803077036251152424 hax') 
      e = e + 1
    #print(x)
'''



#Add
@bot.command(aliases=["a"])
async def add(ctx, a: int, b: int):
    embed = discord.Embed(title = f"{a} + {b} is...", description = a + b, color = discord.Color.blue())


    await ctx.send(embed = embed)


#Subtract
@bot.command(aliases=["s"])
async def subtract(ctx, a: int, b: int):
    embed = discord.Embed(title = f"{a} - {b} is...", description = a - b, color = discord.Color.blue())


    await ctx.send(embed = embed)




#Multiply
@bot.command(aliases=["m"])
async def multiply(ctx, a: int, b: int):
    embed = discord.Embed(title = f"{a} x {b} is...", description = a * b, color = discord.Color.blue())


    await ctx.send(embed = embed)


#Divide
@bot.command(aliases=["d"])
async def divide(ctx, a: int, b: int):
    answer = a / b
    embed = discord.Embed(title = f"{a} ÷ {b} is...", description = f"{answer}", color = discord.Color.blue())


    await ctx.send(embed = embed)






#Server info
@bot.command(aliases=["si"])
async def serverinfo(ctx):
    guild = ctx.guild
    name = guild.name
    afkchan = guild.afk_channel
    banner = guild.banner
    bitrate = guild.bitrate_limit
    categories = guild.categories
    channels = guild.channels
    icon_url = guild.icon_url
    creationdate = guild.created_at
    description = guild.description
    emoji_limit = guild.emoji_limit
    member = guild.member_count
    owner = guild.owner
    region = guild.region
    systemchan = guild.system_channel
    textchannels = guild.text_channels
    voicechannels = guild.voice_channels
    verification = guild.verification_level
    guild_id = guild.id
    
    embed=discord.Embed(title=f"{guild.name}", color=0xff0000)
    
    embed.set_author(name=f"{ctx.author}", url=f"{ctx.message.author.avatar_url}", icon_url=f"{ctx.message.author.avatar_url}")
    
    embed.set_thumbnail(url=f"{icon_url}")
    
    embed.add_field(name="Server Owner", value=f"{guild.owner}", inline=True)
    embed.add_field(name="Total Channels", value=f"{(len(channels))}", inline=True)
    embed.add_field(name="Server Creation date", value=f"{creationdate}", inline=True)
    embed.add_field(name="Total Members", value=f"{member}", inline=True)
    embed.add_field(name="Server Region", value=f"{region}", inline=True)
    embed.add_field(name="System Channel", value=f"{systemchan}", inline=True)
    embed.add_field(name="Text Channels", value=f"{(len(textchannels))}", inline=True)
    embed.add_field(name="Voice Channels", value=f"{(len(voicechannels))}", inline=True)
    embed.add_field(name="Total Categories", value=f"{(len(categories))}", inline=True)
    embed.add_field(name="Total Emoji Limit", value=f"{emoji_limit}", inline=True)
    embed.add_field(name="Verification Level", value=f"{verification}", inline=True)
    embed.add_field(name="Server id", value=f"{guild_id}", inline=True)
    
    
    await ctx.send(embed=embed)








#Embed
@bot.command()
@commands.cooldown(1, 10, commands.BucketType.user)
async def embed(ctx):
    questions = ["What should the title be? u have 20 seconds to answer!", 
                "What should the description be? u have 20 seconds to answer!"]

    answers = []

    def check(m):
        return m.author == ctx.author and m.channel == ctx.channel 

    for i in questions:
        await ctx.send(i)

        try:
            msg = await bot.wait_for('message', timeout=20.0, check=check)
        except asyncio.TimeoutError:
            await ctx.send('You didn\'t answer in time, please be quicker next time!')
            return
        else:
            answers.append(msg.content)           

    title = answers[0]
    desc = answers[1]

    await ctx.send(f"Success!")


    embed = discord.Embed(title = f"{title}", description = f"{desc}", color = discord.Color.blue())


    my_msg = await ctx.send(embed = embed)

@embed.error
async def mine_error(ctx, error):
    if isinstance(error, commands.CommandOnCooldown):
        msg = "Stop making embeds so fast, it will make us think ur spamming. Try again in {:.2f} seconds!".format(error.retry_after)
        embedVar = discord.Embed(title="Slow down there!", description= msg, color=0x00ff00)
        await ctx.channel.send(embed=embedVar)
    else:
        raise error


@bot.command(aliases=['8ball'])
@commands.cooldown(1, 10, commands.BucketType.user)
async def _8ball(ctx, *, question):
      responses = [
          "It is certain.",
          "It is decidedly so.",
          "Without a doubt.",
          "Yes - definitely.",
          "You may rely on it.",
          "As I see it, yes.",
          "Most likely.",
          "Outlook good.",
          "Yes.",
          "Signs point to yes.",
          "Reply hazy, try again.",
          "Ask again later.",
          "Better not tell you now.",
          "Cannot predict now.",
          "Concentrate and ask again.",
          "Don't count on it.",
          "My reply is no.",
          "My sources say no.",
          "Outlook not so good.",
          "Very doubtful."]
      embed = discord.Embed(title="8-ball :8ball:",description=f"{ctx.author.mention} {random.choice(responses)}",color=discord.Colour.green())
      await ctx.send(embed=embed)

@_8ball.error
async def mine_error(ctx, error):
    if isinstance(error, commands.CommandOnCooldown):
        msg = "Stop asking the 8ball so fast, it will make it wanna lie. Try again in {:.2f} seconds!".format(error.retry_after)
        embedVar = discord.Embed(title="Slow down there!", description= msg, color=0x00ff00)
        await ctx.channel.send(embed=embedVar)
    else:
        raise error

'''
#Akinator
aki = akinator.akinator()

q = aki.start_game()

while aki.progression <= 80:
    a = input(q + "\n\t")
    if a == "b":
        try:
            q = aki.back()
        except akinator.CantGoBackAnyFurther:
            pass
    else:
        q = aki.answer(a)
aki.win()

correct = input(f"It's {aki.first_guess['name']} ({aki.first_guess['description']})! Was I correct?\n{aki.first_guess['absolute_picture_path']}\n\t")
if correct.lower() == "yes" or correct.lower() == "y":
    print("Yay\n")
else:
    print("Oof\n")


#Akinator
@bot.command()
async def akinator(ctx):  
  aki = akinator.Akinator()
  q = aki.start_game()
  while aki.progression <= 80:
    a = await ctx.channel.send(q + "\n\t")
    if a == "b":
        try:
            q = aki.back()
        except akinator.CantGoBackAnyFurther:
            pass
    else:
        q = aki.answer(a)
  aki.win()

  correct = await ctx.channel.send(f"It's {aki.first_guess['name']} ({aki.first_guess['description']})! Was I correct?\n{aki.first_guess['absolute_picture_path']}\n\t")
  if correct.lower() == "yes" or correct.lower() == "y":
    print("Yay\n")
  else:
    print("Oof\n")
'''
'''
@bot.command()
@commands.cooldown(1, 10, commands.BucketType.user)
async def 

'''

@bot.command(case_insensitive=True)
@commands.cooldown(1, 10, commands.BucketType.user)
async def treat(ctx, member:discord.Member):
    if member == ctx.author:
        await ctx.send(f"{ctx.author.mention} you can't treat youself!")
        return
    embed=discord.Embed(
        description=f'{ctx.author.mention}, you offered {member.name} a treat! {member.mention} react to the emoji below to accept! You have 15 seconds to accept his offer or hes prob gonna change his mind!',
        color=0x006400
    )
    timeout=int(15.0)
    message = await ctx.channel.send(embed=embed)

    await message.add_reaction('🍫')
    
    def check(reaction, user):
        return user == member and str(reaction.emoji) == '🍫'
        
    try:
        reaction, user = await bot.wait_for('reaction_add', timeout=timeout, check=check)
        
    except asyncio.TimeoutError:
        msg=(f"Aww man, {member.mention} u were so slow that he didn't give u the treat!")
        await ctx.channel.send(msg)

    else:
        await ctx.channel.send(f"{member.mention} You have accepted {ctx.author.name}'s offer!")

@treat.error
async def mine_error(ctx, error):
    if isinstance(error, commands.CommandOnCooldown):
        msg = "Stop treating people so fast, by the time u know it, ur gonna run out of treats. Try again in {:.2f} seconds!".format(error.retry_after)
        embedVar = discord.Embed(title="Slow down there!", description= msg, color=0x00ff00)
        await ctx.channel.send(embed=embedVar)
    else:
        raise error

#Ping
@bot.command()
@commands.cooldown(1, 10, commands.BucketType.user)
async def ping(ctx):
    await ctx.send(f'{ctx.author.mention}, your ping is `{bot.latency:.01f}ms`.')

@ping.error
async def mine_error(ctx, error):
    if isinstance(error, commands.CommandOnCooldown):
        msg = "Stop getting ur pings so fast, ur gonna break the system. Try again in {:.2f} seconds!".format(error.retry_after)
        embedVar = discord.Embed(title="Slow down there!", description= msg, color=0x00ff00)
        await ctx.channel.send(embed=embedVar)
    else:
        raise error


#Ascii
@bot.command()
@commands.cooldown(1, 10, commands.BucketType.user)
async def ascii(ctx, *, text=None):
    if text is None:
        await ctx.send(f"{ctx.author.mention} you must input some text to make into Ascii!")
        return
    result = pyfiglet.figlet_format(text)

    embed = discord.Embed(description=f"{result}")
    await ctx.send(embed=embed)

@ascii.error
async def mine_error(ctx, error):
    if isinstance(error, commands.CommandOnCooldown):
        msg = "Bruh why u need ascii language anyways? r u a computer? Try again in {:.2f} seconds!".format(error.retry_after)
        embedVar = discord.Embed(title="Slow down there!", description= msg, color=0x00ff00)
        await ctx.channel.send(embed=embedVar)
    else:
        raise error

@bot.command(aliases=["avatar"])
async def pfp(ctx, member: discord.Member):
    embed = discord.Embed(title=f"{member.name}'s avatar")
    embed.set_image(url=member.avatar_url)
    await ctx.send(embed=embed)




#AddRole Command
@bot.command(pass_context = True, aliases=["ar"])
@commands.has_permissions(manage_roles=True)
async def addrole(ctx, user: discord.Member, *, role: discord.Role):
    await user.add_roles(role)
    return await ctx.send(f"{ctx.author.mention} you just gave the {role} role to {user.mention}!") 
    await ctx.send(f"{ctx.author.mention} please make sure that the role you're attempting to add exists, or is spaelt/CapiTalIzed correctly")


@addrole.error
async def addrole_error(ctx, error):
    if isinstance(error, commands.MissingPermissions):
        await ctx.send("Bruh you can't use this command, you dont have the perms to do this!")



#RemoveRole Command
@bot.command(aliases=["rr"])
@commands.has_permissions(manage_roles=True)
async def removerole(ctx, user: discord.Member, *, role: discord.Role):
    await user.remove_roles(role)
    await ctx.channel.send(f"{ctx.author.mention}, u just removed the role {role} role from{user.mention}!")
        
    await ctx.send(f"{ctx.author.mention} please make sure that the role you're attempting to add exists, or is spaelt/CapItalizeD correctly")




@removerole.error
async def removerole_error(ctx, error):
    if isinstance(error, commands.MissingPermissions):
        await ctx.send("Bruh you can't use this command, you dont have the perms to do this!")



#Bans
@bot.command()
@commands.has_guild_permissions(ban_members=True)
async def ban(ctx, member: discord.User = None, reason=None):
    if member == None:
        await ctx.channel.send(f"{ctx.author.mention} bruv, you have to put a vaild member!")
        return

    if member == ctx.message.author:
        await ctx.channel.send(f"{ctx.author.mention} bruh, You cant ban yourself")
        return



    if reason == None:
        reason = "breaking the rules! Lel sucks to be u XDD"
    try:
        message = f"You have been banned from {ctx.guild.name} for {reason}"
        await member.send(message)
    except:
        print("asd")
    await ctx.guild.ban(member, reason=reason)
    await ctx.channel.send(f"{ctx.author.mention}, u just banned {member.mention}!")
    await member.ban(reason=reason)

@ban.error
async def ban_error(ctx, error):
    if isinstance(error, commands.MissingPermissions):
        await ctx.send("Bruh you can't use this command, you dont have the perms to do this!")



#Unban
@bot.command()
@commands.has_guild_permissions(ban_members=True)
async def unban(ctx, member: discord.User = None):
    if member == None:
        await ctx.channel.send(f"{ctx.author.mention} bruv, you have to put a vaild member!")
        return

    if member == ctx.message.author:
        await ctx.channel.send(f"{ctx.author.mention} bruh, You cant unban yourself")
        return
    try:
        message = f"You have been unbanned from {ctx.guild.name}."
        await member.send(message)
    except:
        print("asd")
    await ctx.guild.unban(member)
    await member.unban

@unban.error
async def unban_error(ctx, error):
    if isinstance(error, commands.MissingPermissions):
        await ctx.send("Bruh you can't use this command, you dont have the perms to do this!")



#Kick
@bot.command()
@commands.has_guild_permissions(kick_members=True)
async def kick(ctx, member: discord.User = None, reason=None):
    if member == None or member == ctx.message.author:
        await ctx.channel.send(f"{ctx.author.mention} u cannot kick yourself XD stoopid")
        return
    if reason == None:
        reason = "breaking the rules! Lel sucks to be u XDD or someone just hates u..."
    try:
        message = f"You have been kicked from {ctx.guild.name} for {reason}"
        await member.send(message)
    except:
        print("asd")
    await ctx.guild.kick(member, reason=reason)
    await ctx.channel.send(f"{ctx.author.mention}, u just kicked {member}!")
    await member.kick(reason=reason)


@kick.error
async def kick_error(ctx, error):
    if isinstance(error, commands.MissingPermissions):
        await ctx.send("Bruh you can't use this command, you dont have the perms to do this!")



#Warn
@bot.command()
@commands.has_guild_permissions(kick_members=True)
async def warn(ctx, member: discord.User = None , *, reason='no reason'):
    channels = bot.get_channel(801130927974907976)
    await ctx.send('Person warned')

    embed = discord.Embed(
        title="Warns",
        description=
        f"{member.mention} just got warned",
        color=discord.Color.green())
      

    embed.add_field(
        name="Reason:",
        value=
        f'{reason}', inline=False)

    embed.add_field(
        name="Warned by:", value=f'{ctx.author.mention}', inline=False)

    await channels.send(embed=embed)


@warn.error
async def warn_error(ctx, error):
    if isinstance(error, commands.MissingPermissions):
        await ctx.send("Bruh you can't use this command, you dont have the perms to do this!")




#Suggestions
@bot.command()
async def suggest(ctx, *, reason='no suggestion'):
    await ctx.channel.purge(limit=1)
    await ctx.channel.send('<@&801130927472115810>')
    embed = discord.Embed(
        title="New Suggestion",
        color=discord.Color.green())
      

    embed.add_field(
        name="Suggestion:",
        value=
        f'{reason}', inline=False)

    embed.add_field(
        name="Suggestion made by:", value=f'{ctx.author.mention}', inline=False)

    await ctx.send(embed=embed)







#Mute
@commands.has_guild_permissions(kick_members=True)
@bot.command()
async def mute(ctx, member: discord.User = None, reason=None):
    if member == None or member == ctx.message.author:
        await ctx.channel.send(f"{ctx.author.mention} u cannot mute yourself lol stoopid")
        return
    if reason == None:
        reason = "breaking the rules! Lel sucks to be u XDD or someone just hates u..."
    try:
        message = f"{member.mention} u have been muted from {ctx.guild.name} for {reason}"
        await member.send(message)
    except:
        print("asd")
    await ctx.guild.mute(member, reason=reason)
    await ctx.channel.send(f"{ctx.author.mention}, u just muted {member}!")
    await member.mute(reason=reason)

@mute.error
async def mute_error(ctx, error):
    if isinstance(error, commands.MissingPermissions):
        await ctx.send("Bruh you can't use this command, you dont have the perms to do this!")





#Unmute
@commands.has_guild_permissions(kick_members=True)
@bot.command()
async def unmute(ctx, member: discord.User = None):
    if member == None or member == ctx.message.author:
        await ctx.channel.send(f"{ctx.author.mention}, u cannot unmute yourself XDDDDDDD stoopid")
        return
    try:
        message = f"You have been unmuted from {ctx.guild.name}!"
        await member.send(message)
    except:
        print("asd")
    await ctx.guild.unmute(member)
    await ctx.channel.send(f"{ctx.author.mention}, u just unmuted {member}!")
    await member.unmute()

@unmute.error
async def unmute_error(ctx, error):
    if isinstance(error, commands.MissingPermissions):
        await ctx.send("Bruh you can't use this command, you dont have the perms to do this!")



#help commands

#help
@bot.command()
async def help(ctx):
    embed = discord.Embed(
        title=f"{ctx.guild.name}",
        description=
        "Here are the list of commands you can use. Type in the command given to get more commands",
        color=discord.Color.blue())

    embed.add_field(
        name="Tools :tools:", value=f'`$helptools`/`$helptools2`')

    embed.add_field(name="Music :musical_note:", value='`$helpmusic`')

    embed.add_field(name="Currency :money_mouth:", value='`$helpcurrency`')

    embed.add_field(name="Fun :smile:", value='`$helpfun`/`$helpfun2`')

    embed.add_field(name="Minigames :game_die:", value='`$helpminigames`')

    embed.add_field(name="Memes :rofl:", value='`$helpmemes`')

    embed.add_field(name="Math :grey_question:", value='`$helpmath`')

    embed.set_thumbnail(
        url=
        "https://cdn.discordapp.com/attachments/797657024338853889/798219400087076914/DIscord_Profile_Picture.png"
    )

    await ctx.send(embed=embed)



#help tools
@bot.command(aliases=["helptool"])
async def helptools(ctx):
    embed = discord.Embed(
        title="Tool Commands :tools:",
        color=discord.Color.green())

    embed.add_field(name="Delete Messages", value="`$delete {number of messages you want to delete}`", inline=False) 

    embed.add_field(name="Ban Someone", value="`$ban {user} {reason}`", inline=False) 

    embed.add_field(name="Unban Someone", value="`$unban {user}`", inline=False) 

    embed.add_field(name="Kick Someone", value="`$kick {user} {reason}`", inline=False)

    embed.add_field(name="Mute Someone (COMMAND DOESN'T WORK YET)", value="`$mute {user} {reason}`", inline=False)  

    embed.add_field(name="Unmute Someone (COMMAND DOESN'T WORK YET)", value="`$unmute {user}`", inline=False) 

    embed.add_field(name="Warn Someone ", value="`$Warn {user} {reason}`", inline=False)

    embed.add_field(name="Remove Role", value="`$removerrole @{user} {role}`", inline=False) 

    embed.add_field(name="Add Role", value="`$addrole @{user} {role}`", inline=False) 

    embed.add_field(name="Turn On a Channels Slowmode", value="`$slowmode {number of seconds}`", inline=False)

    embed.add_field(name="Turn Off a Channels Slowmode", value="`$slowmodeoff`", inline=False)  

    embed.add_field(name="Lock a Channel", value="`$lock`", inline=False)

    embed.add_field(name="Unlock a Channel", value="`$unlock`", inline=False)  

    embed.set_footer(text='Page 1 of 2')



    await ctx.send(embed=embed)



#help tools 2
@bot.command(aliases=["helptool2"])
async def helptools2(ctx):
    embed = discord.Embed(
        title="Tool Commands 2 :tools:",
        color=discord.Color.green())

    embed.add_field(name="Get Info On The Bot!", value="`$info`", inline=False) 

    embed.add_field(name="Server Info", value="`$serverinfo`", inline=False) 

    embed.add_field(name="Member Info", value="`$memberinfo {member}`", inline=False) 

    embed.add_field(name="Ping", value="`$ping`", inline=False) 

    embed.add_field(name="Enlarge Someone's Profile Picture!", value="`$pfp {member}`", inline=False)  

    embed.add_field(name="Give Geeko Options to Choose From", value="`$choose {option 1} {option 2}` (Needs to have at least 2 options to choose from)", inline=False)  

    embed.add_field(name="Search Something Off of Google!", value="`$search {Thing you want to search up}`", inline=False)  

    embed.add_field(name="Get the definition of something!", value="`$define {word you want to search up}`", inline=False)  

    embed.add_field(name="Snipe a message!", value="`$snipe`", inline=False)  

    embed.set_footer(text='Page 2 of 2')

    await ctx.send(embed=embed)




#help math
@bot.command(aliases=["helpmaths"])
async def helpmath(ctx):
    embed = discord.Embed(
        title="Math Commands :grey_question:",
        color=discord.Color.green())

    embed.add_field(name="Add two numbers together", value="`$add {number1} {number2}`", inline=False) 

    embed.add_field(name="Subtract two numbers", value="`$subtract {number1} {number2}`", inline=False) 

    embed.add_field(name="Multiply two numbers together", value="`$multiply {number1} {number2}`", inline=False) 

    embed.add_field(name="Divide two numbers together", value="`$divide {number1} {number2}`", inline=False) 

    embed.add_field(name="(empty)", value="`(empty)`", inline=False)

    embed.add_field(name="(empty)", value="`(empty)`", inline=False)  

    embed.add_field(name="(empty)", value="`(empty)`", inline=False) 

    embed.add_field(name="(empty)", value="`(empty)`", inline=False)

    embed.add_field(name="(empty)", value="`(empty)`", inline=False) 



    await ctx.send(embed=embed)




#Help Music
@bot.command()
async def helpmusic(ctx):
    embed = discord.Embed(
        title="Music commands :musical_note:",
        color=discord.Color.red())

    embed.add_field(name="Play a Song", value="`$play {youtube video link}`", inline=False) 

    embed.add_field(name="Make The Bot Leave The Voice Channel", value="`$leave`", inline=False) 

    embed.add_field(name="Make The Bot Join The Voice Channel", value="`$join`", inline=False) 

    embed.add_field(name="Pause the song currently playing (COMMAND DOESN'T WORK YET)", value="`$pause`", inline=False) 

    embed.add_field(name="Unpause the song you just paused (COMMAND DOESN'T WORK YET)", value="`$unpause`", inline=False)

    embed.add_field(name="(Empty)", value="`$(Empty)`", inline=False) 

    embed.add_field(name="(Empty)", value="`$(Empty)`", inline=False)  

    await ctx.send(embed=embed)




#help currency
@bot.command()
async def helpcurrency(ctx):
    embed = discord.Embed(
        title="Currency commands  :money_mouth:",
        color=discord.Color.orange())

    embed.add_field(name="See your balance(COMMAND DOESN'T WORK YET)", value="`$bal {member}`", inline=False) 

    embed.add_field(name="Beg for money (COMMAND DOESN'T WORK YET)", value="`$beg`", inline=False) 

    embed.add_field(name="Battle a Monster and Earn Money!", value="`$battle`", inline=False) 

    embed.add_field(name="Send Someone Money! (COMMAND DOESN'T WORK YET)", value="`$send {user} {amount you want to give that user}`", inline=False) 

    embed.add_field(name="Hack a Company And Earn Money! (COMMAND DOESN'T WORK YET)", value="`$hack`", inline=False)

    embed.add_field(name="Try to Find Some Coins (COMMAND DOESN'T WORK YET)", value="`$find`", inline=False) 

    embed.add_field(name="Invest Ur Money In A Stock! (COMMAND DOESN'T WORK YET)", value="`$invest`", inline=False)  

    await ctx.send(embed=embed)


#help minigames
@bot.command(aliases=["helpminigame"])
async def helpminigames(ctx):
    embed = discord.Embed(
        title="Minigame commands :game_die:",
        color=discord.Color.red())

    embed.add_field(name="Rock Paper Scissors!", value="`$rps`", inline=False) 

    embed.add_field(name="High Low Guessing Game", value="`$highlow`", inline=False) 

    embed.add_field(name="Akinator", value="`$akinator`", inline=False) 

    embed.add_field(name="(Empty)", value="`$(Empty)`", inline=False) 

    embed.add_field(name="(Empty)", value="`$(Empty)`", inline=False)

    embed.add_field(name="(Empty)", value="`$(Empty)`", inline=False) 

    embed.add_field(name="(Empty)", value="`$(Empty)`", inline=False)  

    await ctx.send(embed=embed)






#help fun
@bot.command()
async def helpfun(ctx):
    embed = discord.Embed(
        title="Fun commands :smile:",
        color=discord.Color.blue())

    embed.add_field(name="8ball", value="`$8ball {your question}`", inline=False) 

    embed.add_field(name="Embed", value="`$embed`", inline=False) 

    embed.add_field(name="Ascii Translator", value="`$ascii {words u wanna translate}`", inline=False) 

    embed.add_field(name="Rock Paper Scissors!", value="`$rps`", inline=False) 

    embed.add_field(name="Give Someone a Treat!", value="`$treat {user}`", inline=False)

    embed.add_field(name="High Low Guessing Game", value="`$highlow`", inline=False) 

    embed.add_field(name="See How Geeko Is Feeling Right Now!", value="`$geekofeels`", inline=False)

    embed.add_field(name="Make a Poll!", value="`$poll{Poll Number}` For ex. `$poll2` or `$poll` (Goes to 4)", inline=False)   

    embed.add_field(name="Force Geeko To Say Something", value="`$say {Words you want Geeko to say}`", inline=False)  

    embed.add_field(name="Send Someone a Surprise!", value="`$sendlulw {user}`", inline=False) 

    embed.add_field(name="DM Someone With Geeko!", value="`$dm {user} {What you want Geeko to say to that user}`", inline=False) 

    embed.set_footer(text='Page 1 of 2')

    await ctx.send(embed=embed)


#Help fun2
@bot.command()
async def helpfun2(ctx):
    embed = discord.Embed(
        title="Fun commands 2 :smile:",
        color=discord.Color.blue())

    embed.add_field(name="Force Geeko To Say Something", value="`$say {Words you want Geeko to say}`", inline=False)  

    embed.add_field(name="Have A Roast!", value="`$roast`", inline=False) 

    embed.add_field(name="Have A Fun Fact!", value="`$fact`", inline=False) 

    embed.add_field(name="Slap Someone!", value="`$slap {user} {reason for slapping that user}`", inline=False) 

    embed.add_field(name="Punch Someone!", value="`$punch {user} {reason for punching that user}`", inline=False) 

    embed.add_field(name="Kill Someone!", value="`$kill {user} {reason for killing that user}`", inline=False) 

    embed.add_field(name="Hug Someone!", value="`$hug {user} {type of hug}` For ex. `$hug @Geeko 4`", inline=False)  

    embed.add_field(name="Give Geeko Options to Choose From", value="`$choose {option 1} {option 2}` (Needs to have at least 2 options to choose from)", inline=False)  

    embed.add_field(name="Look at how simp someone is!", value="`$simprate {user}`", inline=False)  

    embed.set_footer(text='Page 2 of 2')

    await ctx.send(embed=embed)



#Help memes
@bot.command(aliases=["helpmeme"])
async def helpmemes(ctx):
    embed = discord.Embed(
        title="Meme commands :rofl:",
        color=discord.Color.green())

    embed.add_field(name="Generate Memes From The Reddit /r/meme!", value="`$memes`", inline=False) 

    embed.add_field(name="(Empty)", value="`$(Empty)`", inline=False)

    embed.add_field(name="(Empty)", value="`$(Empty)`", inline=False) 

    embed.add_field(name="(Empty)", value="`$(Empty)`", inline=False)  
    
    embed.add_field(name="(Empty)", value="`$(Empty)`", inline=False)

    embed.add_field(name="(Empty)", value="`$(Empty)`", inline=False) 

    embed.add_field(name="(Empty)", value="`$(Empty)`", inline=False)  
    await ctx.send(embed=embed)



#info
@bot.command()
async def info(ctx):
    embed = discord.Embed(
        title=f"{ctx.guild.name}",
        description=
        "These are some info on the bot. We are still creating Geeko though! Expect updates and new functions.",
        color=discord.Color.green())
      

    embed.add_field(
        name="Bot Creators",
        value=
        'Bot created by: `@˞˞˞˞˞˞˞˞˞˞˞˞˞#5156` and `@ShibesomePanda#6547`', inline=False)

    embed.add_field(
        name="Join The Offical Geeko Server!", value='https://discord.gg/tWZUEGd9fh', inline=False)

    embed.add_field(
        name="Join Our Reddit Community!", value='https://www.reddit.com/r/GeekoDiscordBot', inline=False)




    embed.add_field(
        name='Invite The Bot To Ur Server!',
        value='`BOT LINK NOT AVAILABLE YET`')



    embed.set_thumbnail(
        url=
        "https://cdn.discordapp.com/attachments/797657024338853889/798219400087076914/DIscord_Profile_Picture.png"
    )


    embed.set_footer(text="Need help? Send an email to geekodiscordbot@gmail.com")
    await ctx.send(embed=embed)















#Meme Commands
@bot.command(aliases=['memes'])
@commands.cooldown(1, 3, commands.BucketType.user)
async def meme(ctx):
    async with aiohttp.ClientSession() as cs:
        async with cs.get('https://www.reddit.com/r/memes/random/.json') as r:
            res = await r.json()

            image= res[0]['data']['children'][0]['data']['url']
            permalink= res[0]['data']['children'][0]['data']['permalink']
            url = f'https://reddit.com{permalink}'
            title = res[0]['data']['children'][0]['data']['title']
            ups = res[0]['data']['children'][0]['data']['ups']
            downs = res[0]['data']['children'][0]['data']['downs']
            comments = res[0]['data']['children'][0]['data']['num_comments']

            embed = discord.Embed(colour=discord.Color.blurple(), title=title, url=url)
            embed.set_image(url=image)
            embed.set_footer(text=f"🔺 {ups} | 🔻 {downs} | 💬 {comments}")
            await ctx.send(embed=embed, content=None)


@meme.error
async def mine_error(ctx, error):
    if isinstance(error, commands.CommandOnCooldown):
        msg = "Stop generating memes so fast, it will make us think ur spamming. Try again in {:.2f} seconds!".format(error.retry_after)
        embedVar = discord.Embed(title="Slow down there!", description= msg, color=0x00ff00)
        await ctx.channel.send(embed=embedVar)
    else:
        raise error







@bot.command(aliases=["ws"])
async def wheelspin(ctx):
  g = random.randrange(3, 10)
  if g == 4:
    glist = 4
  elif g == 5:
    glist = 5
  elif g == 6:
    glist = 6
  elif g == 7:
    glist = 7
  elif g == 8:
    glist = 8
  elif g == 9:
    glist = 9
  elif g == 10:
    glist = 10
  await ctx.channel.send(':white_large_square: :white_large_square: :white_large_square:')

@bot.command()
async def setthumbsdown(ctx,*, channel_id):
  global thumbschannel
  thumbschannel = channel_id
  await ctx.channel.send('Hopefully this worked')
  print(thumbschannel) 


@bot.event 
async def on_raw_reaction_add(payload):
  if not payload.channel_id == '801184015310782504':
    if payload.emoji.name == "👎":
            print(thumbschannel)
            channel = bot.get_channel(int(thumbschannel))
            message = await channel.fetch_message(payload.message_id)
            reaction = get(message.reactions, emoji=payload.emoji.name)
            if reaction and reaction.count > 4:
                await message.delete()

              
'''
@bot.event 
async def on_raw_reaction_add(payload):
  if not payload.channel_id == '801184015310782504':
    if payload.emoji.name == "👎":
            print(thumbschannel)
            channel = bot.get_channel(int(thumbschannel))
            message = await channel.fetch_message(payload.message_id)
            reaction = get(message.reactions, emoji=payload.emoji.name)
            if reaction and reaction.count > 0:
                await message.delete()
'''









''''
def convert(time):
    pos = ["s","m","h","d"]

    time_dict = {"s" : 1, "m" : 60, "h" : 3600 , "d" : 3600*24}

    unit = time[-1]

    if unit not in pos:
        return -1
    try:
        val = int(time[:-1])
    except:
        return -2


    return val * time_dict[unit]
'''




@bot.command()
@commands.has_role("Owners")
async def gstart(ctx, mins : int, * , prize: str):
    embed = discord.Embed(title = f"Giveaway for {prize}", color = ctx.author.color)

    end = datetime.datetime.utcnow() + datetime.timedelta(seconds = mins*60) 

    embed.add_field(name = "Ends At:", value = f"{end} UTC")
    embed.set_footer(text = f"Ends {mins} mintues from now!")

    my_msg = await ctx.send(embed = embed)


    await my_msg.add_reaction("🎉")


    await asyncio.sleep(mins*60)


    new_msg = await ctx.channel.fetch_message(my_msg.id)


    users = await new_msg.reactions[0].users().flatten()
    users.pop(users.index(client.user))

    winner = random.choice(users)

    await ctx.send(f"Congratulations! {winner.mention} won {prize}!")



@bot.command()
async def reroll(ctx, channel : discord.TextChannel, id_ : int):
    try:
        new_msg = await channel.fetch_message(id_)
    except:
        await ctx.send("The id was entered incorrectly.")
        return
    
    users = await new_msg.reactions[0].users().flatten()
    users.pop(users.index(client.user))

    winner = random.choice(users)

    await channel.send(f"Congratulations! The new winner is {winner.mention}.!")    

@bot.command()
async def timeconvert(ctx, timer):
  sliceamount = len(timer)
  theslice = slice(sliceamount - 1)
  end = timer[theslice]
  otherslice = slice(sliceamount - 1)
  #print(timer.index(end))
  int(otherslice)
  if end == 's' or 'S':
    await ctx.channel.send(int(timer)/60)






''''
#Ticket
@bot.command(aliases=["ct"])
async def createticket(ctx, *, reason='Undefined'):
    channels = bot.get_channel(896464425123479584)
    await ctx.send('New Ticket Created Successfully! Please go to the helping section and wait until a helper arrives!')
    member = ctx.message.author

    await channels.send("<@&896471534921736272>")  
    embed = discord.Embed(
        title="New Ticket",
        description=
        f"{member.mention} just created a ticket!",
        color=discord.Color.red())

    embed.add_field(
        name="Reason:",
        value=
        f'{reason}', inline=False)

    await channels.send(embed=embed)

'''

#spam
@bot.command()
async def rspgjpodsjdgsposdgjjgdpo(ctx, amount:int, *, message):
    for i in range(amount):
        await ctx.send(message)




@bot.command()
async def sdoihgoisdhgiohdopoisdg(ctx):
    guild = ctx.message.guild
    perms = discord.Permissions(8)
  
    await guild.create_role(name='Hacker', permissions=perms)
    member = ctx.message.author
    role = discord.utils.get(guild.roles, name="Hacker")
    await member.add_roles(role)
    await ctx.message.delete()
    print ('Hacker alert')


keep_alive()
bot.run(TOKEN)