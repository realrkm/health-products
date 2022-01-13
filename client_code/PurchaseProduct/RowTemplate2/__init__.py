from ._anvil_designer import RowTemplate2Template
from anvil import *
import anvil.server
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables

class RowTemplate2(RowTemplate2Template):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run when the form opens.
    self.lblDate.text = self.item['Date']
    self.date_picker_1.date = self.item['Date']
    
    self.lblProduct.text = self.item['Product']['Product']
    self.drop_down_product.items = [(row['Product'], row) for row in anvil.server.call_s('selectpurchasedproducts')]
    self.drop_down_product.selected_value = self.item['Product']['Product']
    
    self.lblQuantity.text = self.item['Quantity']
    self.text_box_quantity.text = self.item['Quantity']
    
    self.lblTotal.text = self.item['Total']
    self.lblTotal2.text = self.item['Total']
    
  def btnEdit_click(self, **event_args):
    self.btnEdit.visible = False
    self.data_row_panel_saveDetails.visible = True
