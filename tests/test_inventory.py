from pages.inventory_page import InventoryPage

def testInventory(logged_in_user):
    inventoryPage = InventoryPage(logged_in_user)

    # Item selection
    inventoryPage.itemSeletion()

    # Item Check
    inventoryPage.itemCheck()

