import discord
from discord.ext import commands
import os
import random
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
TOKEN = os.getenv('TOKEN')

# Bot setup
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='?', intents=intents)

# Agent Data
AGENTS = {
    "Astra": {"emoji": "<:astra:1445160637616361472>", "file": "astra.png"},
    "Breach": {"emoji": "<:breach:1445160640179077151>", "file": "breach.png"},
    "Brimstone": {"emoji": "<:brimstone:1445160642469171380>", "file": "brimstone.png"},
    "Chamber": {"emoji": "<:chamber:1445160645384208414>", "file": "chamber.png"},
    "Cypher": {"emoji": "<:cypher:1445160648907685888>", "file": "cypher.png"},
    "Fade": {"emoji": "<:fade:1445160652711923893>", "file": "fade.png"},
    "Gekko": {"emoji": "<:gekko:1445160655064924402>", "file": "gekko.png"},
    "Harbor": {"emoji": "<:harbor:1445160657337978972>", "file": "harbor.png"},
    "Jett": {"emoji": "<:jett:1445160659321880638>", "file": "jett.png"},
    "Kayo": {"emoji": "<:kayo:1445160669040214097>", "file": "kayo.png"},
    "Killjoy": {"emoji": "<:killjoy:1445160670982312086>", "file": "killjoy.png"},
    "Neon": {"emoji": "<:neon:1445160673360478318>", "file": "neon.png"},
    "Omen": {"emoji": "<:omen:1445160676590092378>", "file": "omen.png"},
    "Phoenix": {"emoji": "<:phnx:1445160687994404934>", "file": "phnx.png"},
    "Raze": {"emoji": "<:raze:1445160690141761751>", "file": "raze.png"},
    "Reyna": {"emoji": "<:reyna:1445160692331053108>", "file": "reyna.png"},
    "Sage": {"emoji": "<:sage:1445160694160031795>", "file": "sage.png"},
    "Skye": {"emoji": "<:skye:1445160696852779161>", "file": "skye.png"},
    "Sova": {"emoji": "<:sova:1445160699042205968>", "file": "sova.png"},
    "Viper": {"emoji": "<:viper:1445160701382492271>", "file": "viper.png"},
    "Yoru": {"emoji": "<:yoru:1445160703903404143>", "file": "yoru.png"},
}

class AgentPickerView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    async def pick_agent(self, interaction: discord.Interaction, user_name: str):
        agent_name, agent_data = random.choice(list(AGENTS.items()))
        
        embed = discord.Embed(title=f"{user_name}'s Agent", color=discord.Color.random())
        embed.add_field(name="Agent", value=f"{agent_name} {agent_data['emoji']}", inline=False)
        
        file_path = os.path.join("assets", agent_data["file"])
        if os.path.exists(file_path):
            file = discord.File(file_path, filename=agent_data["file"])
            embed.set_thumbnail(url=f"attachment://{agent_data['file']}")
            await interaction.response.send_message(embed=embed, file=file)
        else:
            await interaction.response.send_message(f"Selected {agent_name}, but image not found!", embed=embed)

    @discord.ui.button(label="Anna", style=discord.ButtonStyle.primary)
    async def anna_button(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.pick_agent(interaction, "Anna")

    @discord.ui.button(label="Shades", style=discord.ButtonStyle.primary)
    async def shades_button(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.pick_agent(interaction, "Shades")

    @discord.ui.button(label="Rookie", style=discord.ButtonStyle.primary)
    async def rookie_button(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.pick_agent(interaction, "Rookie")

    @discord.ui.button(label="Eerie", style=discord.ButtonStyle.primary)
    async def eerie_button(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.pick_agent(interaction, "Eerie")

    @discord.ui.button(label="Scile", style=discord.ButtonStyle.primary)
    async def scile_button(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.pick_agent(interaction, "Scile")

    @discord.ui.button(label="Sysu", style=discord.ButtonStyle.primary)
    async def sysu_button(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.pick_agent(interaction, "Sysu")

    @discord.ui.button(label="Extra 1", style=discord.ButtonStyle.secondary)
    async def extra1_button(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.pick_agent(interaction, "Extra 1")

    @discord.ui.button(label="Extra 2", style=discord.ButtonStyle.secondary)
    async def extra2_button(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.pick_agent(interaction, "Extra 2")

@bot.event
async def on_ready():
    print(f'Logged in as {bot.user} (ID: {bot.user.id})')
    print('------')

@bot.command()
async def picker(ctx):
    """Opens the Valorant Agent Picker."""
    await ctx.send("Pick your agent!", view=AgentPickerView())

if __name__ == "__main__":
    if TOKEN:
        try:
            bot.run(TOKEN)
        except discord.errors.PrivilegedIntentsRequired:
            print("\nError: Privileged Intents are not enabled!")
            print("Please go to the Discord Developer Portal -> Select your App -> Bot -> Privileged Gateway Intents")
            print("Enable 'Message Content Intent' and Save Changes.\n")
    else:
        print("Error: TOKEN not found in .env file.")
