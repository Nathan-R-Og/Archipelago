from typing import List, Dict
from dataclasses import dataclass
from worlds.AutoWorld import PerGameCommonOptions
from Options import Choice, DefaultOnToggle, Option, OptionGroup, Range, Toggle

from .Types import VOTVGoal
from .Constants import (
    max_days,
    max_signal_locations,
    max_daily_tasks_locations,
    max_fuse_replacement_locations,
    max_server_repair_locations,
    max_transformer_repair_locations,
    max_trash_cleaning_locations
)

DefaultOffToggle = Toggle

# If youve ever gone to an options page and seen how sometimes options are grouped
# This is that
def create_option_groups() -> List[OptionGroup]:
    option_group_list: List[OptionGroup] = []
    for name, options in votv_option_groups.items():
        option_group_list.append(OptionGroup(name=name, options=options))

    return option_group_list

class Objective(Choice):
    """
    Determines what is the objective of the run.
    Kerfur-Omega: Build a Kerfur-Omega (requires all parts and recipes).
    Hell Rock: Get the Hell Rock (requires the 7 Skulls).
    White Argemia Plush: Get the White Argemia Plush (requires the 6 Argemia Plushes).
    Black Argemia Plush: Get the Black Argemia Plush (requires the 6 Argemia Plushe and 7 Skulls).
    Lambert Plush: Summon the Lambert Plush (requires all 4 Runes and the Ritual Knife).
    Green Cabinet: Open the Green Cabinet (requires the 9 Tiles).
    Survive: Survive for a set amount of days. This will automatically enable Days as Items.
    """
    display_name = "Objective"
    option_kerfur_omega = int(VOTVGoal.KERFUR_OMEGA)
    option_hell_rock = int(VOTVGoal.HELL_ROCK)
    option_white_argemia_plush = int(VOTVGoal.WHITE_ARGEMIA_PLUSH)
    option_black_argemia_plush = int(VOTVGoal.BLACK_ARGEMIA_PLUSH)
    option_lambert_plush = int(VOTVGoal.LAMBERT_PLUSH)
    option_green_cabinet = int(VOTVGoal.GREEN_CABINET)
    option_survive = int(VOTVGoal.SURVIVE)
    default = int(VOTVGoal.KERFUR_OMEGA)

class EnableCraftedCapsule(DefaultOffToggle):
    """
    Determines if the Crafted Radioactive Capsule is added as a location.
    """
    display_name = "Enable Crafted Radioactive Capsule"

class SurviveDay(Range):
    """
    Determines the day you need to survive to if the objective is Survive.
    """
    display_name = "Survive Day"
    range_start = 1
    range_end = 50
    default = 50

class DeathLink(DefaultOffToggle):
    """
    Determines if death link is enabled in this run.
    """
    display_name = "Death Link"

class ClimbingAccessibility(Choice):
    """
    Determines if the logic assumes the player is able to use climbing to access locations, or requires a hook to do so.
    None: Assumes climbing will never be used
    Fences: Assumes climbing will only be used for wire fences
    Full: Assumes climbing will be used wherever possible (Alpha roof, Village church)
    """
    display_name = "Climbing Accessibility"
    option_none = 0
    option_fences = 1
    option_full = 2
    default = 1

class DayAsItems(DefaultOffToggle):
    """
    Determines if you need to unlock days as items.
    Automatically enabled if the objective is set to Survive of there are Survive Day locations.
    """
    display_name = "Day As Items"

class ScrapRecipesAsItems(DefaultOffToggle):
    """
    Determines if you need to unlock scrap recipes as items.
    """
    display_name = "Scrap Recipes As Items"

class UpgradesAsItems(Choice):
    """
    Determines if specific upgrades will be created as items.
    """
    display_name = "Upgrades As Items"
    option_none = 0
    """No upgrade items"""
    option_useful = 1
    """Only useful and progression upgrade items"""
    option_all = 2
    """All upgrade items"""
    default = 1

class PhysicalModulesAsItems(Choice):
    """
    Determines if physical modules will be created as items.
    """
    display_name = "Physical Modules As Items"
    option_none = 0
    """No physical modules items"""
    option_useful = 1
    """Only useful and progression physical modules items"""
    option_all = 2
    """All physical modules items"""
    default = 1

class ATVUpgradesAsItems(Choice):
    """
    Determines if ATV upgrades will be created as items.
    """
    display_name = "ATV Upgrades As Items"
    option_none = 0
    """No ATV upgrade items"""
    option_useful = 1
    """Only useful and progression ATV upgrade items"""
    option_all = 2
    """All ATV upgrade items"""
    default = 1

class WorldItems(Choice):
    """
    Determines what world items are shuffled. Overall, only items that are unique, scarce, or noteworthy will be shuffled. Junk is left untouched.
    None: No world items
    Base: World items typically found in a regular blind playthrough, in the open. Assumes exploration of all obvious landmarks
    Hidden: World items that are a bit more out of the way but can still be stumbled upon, either because of closeness or hints
    Extreme: World items that include very obscure items that will most likely be found via the wiki, and not in-game info
    """
    display_name = "World Items"
    option_none = 0
    option_base = 1
    option_hidden = 2
    option_extreme = 3
    default = 2

class DoorsAsItems(DefaultOffToggle):
    """
    Determines if doors start jammed until a certain item is found.
    """
    display_name = "Doors As Items"

class BreakersAsItems(DefaultOffToggle):
    """
    Determines if non-utilities breakers start unable to be activated until a certain item is found.
    """
    display_name = "Breakers As Items"

class AriralReputationItems(Range):
    """
    Determines how many items that give positive reputation will be added. These items will be marked as useful.
    Consider turning this up for long runs, in particular if you have Shrimp Packs as items (if Argemia Plushes include the CMY plushes).
    If this is above 0, traps can also generate negative reputation items.
    """
    display_name = "Positive Ariral Reputations Items"
    range_start = 0
    range_end = 50
    default = 0

class AriralReputationAmount(Range):
    """
    Determines how much reputation the items give (or take, in case of traps).
    """
    display_name = "Positive Ariral Reputations Amount"
    range_start = 0
    range_end = 100
    default = 10

class BonusPointsChance(Range):
    """
    Determines the chance for any junk (not trap) item to become Bonus Points.
    If there are more locations than items, remaining slots will always be filled with Bonus Points.
    """
    display_name = "Bonus Points Chance"
    range_start = 0
    range_end = 100
    default = 0

class BonusPointsAmount(Range):
    """
    Determines the amount of points the Bonus Points filler item will give.
    """
    display_name = "Bonus Points Amount"
    range_start = 0
    range_end = 200
    default = 50

class SurviveDayLocations(Range):
    """
    Determines the maximum day to create "Survive Day N" location for.
    Enabling this will automatically enable Days as Items.
    """
    display_name = "Survive Day Locations"
    range_start = 0
    range_end = max_days
    default = 5

class SignalLocations(Range):
    """
    Determines the number of "Sell Level N Signal" locations to create, one for each signal level.
    """
    display_name = "Signal Locations"
    range_start = 0
    range_end = max_signal_locations
    default = 5

class BackwardsSignalLevels(DefaultOnToggle):
    """
    Determines if selling a signal also gives you a location for all the levels underneath.
    For example, selling a level 2 signal would also give a level 0 and level 1 location.
    """
    display_name = "Backwards Signal Levels"

class DailyTaskLocations(Range):
    """
    Determines the number of "Daily Task Done" locations to create.
    """
    display_name = "Daily Task Locations"
    range_start = 0
    range_end = max_daily_tasks_locations
    default = 5

class FuseReplacementLocations(Range):
    """
    Determines the number of "Replace Fuse" locations to create.
    Enabling this will turn map fuses into locations and items as part of the randomization.
    """
    display_name = "Replace Fuse Locations"
    range_start = 0
    range_end = max_fuse_replacement_locations
    default = 5

class ServerRepairLocations(Range):
    """
    Determines the number of "Repair Server" locations to create.
    """
    display_name = "Repair Server Locations"
    range_start = 0
    range_end = max_server_repair_locations
    default = 5

class TransformerRepairLocations(Range):
    """
    Determines the number of "Repair Transformer" locations to create.
    """
    display_name = "Repair Transformer Locations"
    range_start = 0
    range_end = max_transformer_repair_locations
    default = 5

class TrashBagsLocations(Range):
    """
    Determines the number of "Sell 24 Full Trash Bags" locations to create.
    """
    display_name = "Trash Bags Locations"
    range_start = 0
    range_end = max_trash_cleaning_locations
    default = 5

class MaintenanceTasks(DefaultOffToggle):
    """
    Determines if maintenance advancements (cleaning and repairing) are locations.
    Enabling this will turn the map spong into a location and item as part of the randomization.
    """
    display_name = "Maintenance Tasks As Locations"

class CookingTasks(DefaultOffToggle):
    """
    Determines if cooking advancements are locations.
    """
    display_name = "Cooking Tasks As Locations"

class RockCandles(DefaultOffToggle):
    """
    Determines if lighting the rock candles are locations.
    """
    display_name = "Rock Candles As Locations"

# class ShopItems(DefaultOffToggle):
#     """
#     Determines if purchasing shop items are locations.
#     """
#     display_name = "Shop Items As Locations"

class BuriedItems(DefaultOnToggle):
    """
    Determines if items that require digging out are included as locations.
    Locations required by the objective are always enabled. (Example: the Ball Joints for Kerfur-Omega)
    """
    display_name = "Buried Items As Locations"

class TimeSensitive(DefaultOffToggle):
    """
    Determines if locations that are in-game-time-sensitive are enabled.
    Locations required by the objective are always enabled. (Example: the Ball Joints for Kerfur-Omega)
    """
    display_name = "Time Sensitive Locations"

class DayLocked(DefaultOffToggle):
    """
    Determines if locations that are only possible to do after a certain number of in-game days have passed are enabled.
    Locations required by the objective are always enabled. (Example: the Ball Joints for Kerfur-Omega)
    """
    display_name = "Day-Locked Locations"

class FunnySetting(DefaultOffToggle):
    """
    Determines if items that require the "funny setting" are included as locations and items.
    """
    display_name = "Funny Setting"

class ArgemiaPlushes(Choice):
    """
    Determines what argemia plushes are present as locations.
    None: No Argemia plushes
    RGB: Only the Red, Green, and Blue Argemia plushes
    RGBYCM: All the Argemia plushes except the nuclear ones (adds an item to get the "lifecrystal" signal)
    All: All the Argemia plushes
    """
    display_name = "Argemia Plushes As Locations"
    option_none = 0
    option_rgb = 1
    option_rgbycm = 2
    option_all = 3
    default = 1

class PriorityComplexLocations(DefaultOnToggle):
    """
    Determines if locations that require multiple steps are marked as priority.
    """
    display_name="Priority Complex Locations"

class KerfurOmegaEnabled(DefaultOnToggle):
    """
    Determines if Kerfur-Omega locations and items should be enabled, even if it's not the objective.
    Does not include the final location.
    """
    display_name = "Kerfur-Omega Items and Locations Enabled"

class HellRockEnabled(DefaultOnToggle):
    """
    Determines if Hell Rock locations and items should be enabled, even if it's not the objective.
    Does not include the final location.
    """
    display_name = "Hell Rock Items and Locations Enabled"

class LambertPlushEnabled(DefaultOffToggle):
    """
    Determines if Lambert Plush locations and items should be enabled, even if it's not the objective.
    Does not include the final location.
    """
    display_name = "Lambert Plush Items and Locations Enabled"

class GreenCabinetEnabled(DefaultOnToggle):
    """
    Determines if Green Cabinet locations and items should be enabled, even if it's not the objective.
    Does not include the final location.
    """
    display_name = "Green Cabinet Items and Locations Enabled"

class TrapChance(Range):
    """
    Determines the chance for any junk item to become a trap.
    """
    display_name = "Trap Chance"
    range_start = 0
    range_end = 100
    default = 0

@dataclass
class VOTVOptions(PerGameCommonOptions):
    objective:                      Objective
    enable_crafted_capsule:         EnableCraftedCapsule
    survive_day:                    SurviveDay
    death_link:                     DeathLink
    climbing_accessibility:         ClimbingAccessibility
    day_as_items:                   DayAsItems
    scrap_recipes_as_items:         ScrapRecipesAsItems
    upgrades_as_items:              UpgradesAsItems
    physical_modules_as_items:      PhysicalModulesAsItems
    atv_upgrades_as_items:          ATVUpgradesAsItems
    world_items:                    WorldItems
    doors_as_items:                 DoorsAsItems
    breakers_as_items:              BreakersAsItems
    ariral_reputation_items:        AriralReputationItems
    ariral_reputation_amount:       AriralReputationAmount
    bonus_points_chance:            BonusPointsChance
    bonus_points_amount:            BonusPointsAmount
    survive_days_locations:         SurviveDayLocations
    signal_locations:               SignalLocations
    backwards_signal_levels:        BackwardsSignalLevels
    daily_task_locations:           DailyTaskLocations
    fuse_replacement_locations:     FuseReplacementLocations
    server_repair_locations:        ServerRepairLocations
    transformer_repair_locations:   TransformerRepairLocations
    trash_bags_locations:           TrashBagsLocations
    maintenance_tasks:              MaintenanceTasks
    cooking_tasks:                  CookingTasks
    rock_candles:                   RockCandles
    # shop_items:                     ShopItems
    buried_items:                   BuriedItems
    time_sensitive:                 TimeSensitive
    day_locked:                     DayLocked
    funny_setting:                  FunnySetting
    argemia_plushes:                ArgemiaPlushes
    priority_complex_locations:     PriorityComplexLocations
    kerfur_omega_enabled:           KerfurOmegaEnabled
    hell_rock_enabled:              HellRockEnabled
    lambert_plush_enabled:          LambertPlushEnabled
    green_cabinet_enabled:          GreenCabinetEnabled
    trap_chance:                    TrapChance


# This is where you organize your options
# Its entirely up to you how you want to organize it
votv_option_groups: Dict[str, List[type[Option]]] = {
    "Game Options": [
        Objective,
        EnableCraftedCapsule,
        SurviveDay,
        DeathLink
    ],
    "Items Options": [
        WorldItems,
        DayAsItems,
        ScrapRecipesAsItems,
        UpgradesAsItems,
        PhysicalModulesAsItems,
        ATVUpgradesAsItems,
        DoorsAsItems,
        BreakersAsItems,
        AriralReputationItems,
        AriralReputationAmount,
        BonusPointsChance,
        BonusPointsAmount,
        TrapChance
    ],
    "Locations Options": [
        ClimbingAccessibility,
        SurviveDayLocations,
        SignalLocations,
        BackwardsSignalLevels,
        DailyTaskLocations,
        FuseReplacementLocations,
        ServerRepairLocations,
        TransformerRepairLocations,
        TrashBagsLocations,
        MaintenanceTasks,
        CookingTasks,
        RockCandles,
        # ShopItems,
        BuriedItems,
        TimeSensitive,
        DayLocked,
        FunnySetting,
        ArgemiaPlushes,
        PriorityComplexLocations,
        KerfurOmegaEnabled,
        HellRockEnabled,
        LambertPlushEnabled,
        GreenCabinetEnabled
    ]
}
