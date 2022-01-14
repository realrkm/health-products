from ._anvil_designer import SalesDetailsTemplate
from anvil import *
import anvil.server
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
import datetime

class SalesDetails(SalesDetailsTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run when the form opens.
    self.drop_down_product.items = [(row['Product'], row ) for row in anvil.server.call('boughtProducts')]
    self.repeating_panel_1.items = anvil.server.call('fetchSales')
    
    self.refresh()
    
  def refresh(self, **event_args):
    self.set_event_handler("x-refresh", self.refresh)
  
  def updateBalance(self, **event_args):
    row =  self.drop_down_product.selected_value
    if self.drop_down_product.selected_value and self.text_box_quantity_sold.text:
      if self.text_box_amount_paid.text is None:
        self.text_box_balance.text = row['RetailPrice'] * self.text_box_quantity_sold.text
      elif self.text_box_amount_paid.text:
        self.text_box_balance.text = (row['RetailPrice'] * self.text_box_quantity_sold.text) - self.text_box_amount_paid.text
    else:
      self.text_box_balance.text = None
  
  def drop_down_product_change(self, **event_args):
    self.updateBalance()
    
  def text_box_quantity_sold_change(self, **event_args):
    self.updateBalance()
    
  def text_box_amount_paid_change(self, **event_args):
    self.updateBalance()

  def button_save_click(self, **event_args):
    saledate = self.date_picker_sales.date
    product = self.drop_down_product.selected_value
    quantity = self.text_box_quantity_sold.text
    amountpaid = self.text_box_amount_paid.text
    customer = self.text_box_customer.text
    balance = self.text_box_balance.text
    
    if saledate is None:
      alert("Please enter sale date to continue")
    elif saledate > datetime.date.today():
      alert("Sorry, future date not allowed")
      self.date_picker_sales.date = None
    elif product is None:
      alert("Please select product to continue")
    elif quantity is None:
      alert("Please enter quantity sold to continue")
    elif amountpaid is None:
      alert("Please enter amount paid to continue")
    elif saledate and product and quantity and amountpaid >= 0:
      anvil.server.call('addSales',saledate,product,quantity,amountpaid,customer,balance)
      alert("Sales Details Added Successfully")
      
      #Reopen form to sort and refresh purchase items
      open_form('SalesDetails')
      
  def button_close_click(self, **event_args):
    open_form('Main')

  


