## Requirements

- Python 3.10 or newer
- Pillow

### Installing

Install Python from:
https://www.python.org/downloads/

During installation, make sure to enable "Add Python to PATH".

Then open up a command prompt and navigate to your folder and type:

    pip install Pillow

After that, the program can be started using the included `.bat` files.

### Usage Information
The `run.bat` file can start both Enemy Card Creator and Stage Card Creator, depending on what you need.
make sure you have a pack.json file placed in the project folder. The program reads enemy and stage data from this file.
this tool is intended to work with your OWN bcu packs only, as it requires a `pack.json`.
also, this shit is vibecoded like hell, so don't look at the code if you dont want to see horrible code.

# For Enemy Card Creator
The Enemy Card Creator cannot read attack frequency data. Therefore, Attack frequency data has to be manually input per enemy.
The finished card gets output in the Output folder without enemy image. If you want an enemy image, you need to manually add it.
Upon running Enemy Card Creator, the list of enemies from that pack gets saved in the data folder. This data is necessary for Stage Card Creator.
To have custom trait icons working correctly, place custom trait icons in assets\traiticons, the name of the .png should be the exact same as your trait name.

# For Stage Card Creator
For the Stage Card Creator to successfully read Custom Enemy Icons, you need to place Custom Enemy Icons in assets\enemyicon\YOURPACKID
For Custom Enemy Names to be read correctly, the Custom Enemies first need to be loaded via the Enemy Card Creator, which saves a list of enemy names in the data folder.
Output stages get saved into the Output folder, using the Stage's Name. Optionally, you can choose to remove certain enemy lines inside the Stage Card Creator. 

# extract_icons.py
`extract_icons.py` can be used to extract icons for Stage Card Creator.
For Vanilla icons, simply extract BCU assets, and place the script inside the enemy folder which contains all the enemy animations.
For Custom Enemy icons, place the script inside your workspace folder.
Run the `extract_icons.py` script by opening command prompt and running python `extract_icons.py`.
The extracted icons will be saved inside a new folder called "icons".

# Customization
You can customize the background for Enemy Card Creator. Simply go to assets\backgrounds and input a custom background image. 
Sample Background images are 900x2000. Images must atleast be 900x wide, the length of the finished card however is dynamic, and the background simply gets cut off at whatever height the finished card has.
