import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
import anvil.server
from datetime import datetime, timedelta
import anvil.tz


@anvil.server.callable
def fetchProducts():
  return app_tables.tbl_productdetails.search(tables.order_by("Product", ascending=True),User=anvil.users.get_user())
  
@anvil.server.callable
def addProducts(product, distributorprice,retailprice):
  app_tables.tbl_productdetails.add_row(Product=product, DistributorPrice=distributorprice, RetailPrice=retailprice, User=anvil.users.get_user(), DateCreated=(datetime.now(anvil.tz.tzlocal()) + timedelta(hours = 3)).strftime("%d-%m-%Y %H:%M:%S") + ' EAT')
  
@anvil.server.callable
def checkduplicateproduct(product):
  for row in app_tables.tbl_productdetails.search():
    if row['Product'] == product:
      return product

@anvil.server.callable
def updateProducts(productrow, product, distributorprice,retailprice):
  productrow.update(Product=product, DistributorPrice=distributorprice, RetailPrice=retailprice, User=anvil.users.get_user(), DateCreated=(datetime.now(anvil.tz.tzlocal()) + timedelta(hours = 3)).strftime("%d-%m-%Y %H:%M:%S") + ' EAT')
  
@anvil.server.callable
def selectpurchasedproducts():
  return app_tables.tbl_productdetails.search(tables.order_by("Product", ascending=True),User=anvil.users.get_user())

@anvil.server.callable
def addPurchase(date, product, quantity, total):
  app_tables.tbl_productpurchase.add_row(Date=date, Product=product, Quantity=quantity, Total=total,User=anvil.users.get_user(),DateCreated=(datetime.now(anvil.tz.tzlocal()) + timedelta(hours = 3)).strftime("%d-%m-%Y %H:%M:%S") + ' EAT')
  
@anvil.server.callable
def fetchPurchase():
  return app_tables.tbl_productpurchase.search(tables.order_by("Date",ascending=False),tables.order_by("Product", ascending=True),User=anvil.users.get_user())

@anvil.server.callable
def updatePurchase(purchaserow, date, product, quantity, total):
  purchaserow.update(Date=date, Product=product, Quantity=quantity, Total=total,User=anvil.users.get_user(),DateCreated=(datetime.now(anvil.tz.tzlocal()) + timedelta(hours = 3)).strftime("%d-%m-%Y %H:%M:%S") + ' EAT')
  
def removeDuplicatesOnBoughtProducts():
  bought_products = []
  for items in fetchPurchase():
    bought_products.append(items['Product']['Product'])

  bought_products.sort()
  #print("The bought products are ", bought_products)
  
  #Remove duplicates from list item
  bought_products = list(dict.fromkeys(bought_products))
  
  #print("Duplicates removed", bought_products)
  return bought_products

@anvil.server.callable
def boughtProducts(): #list of purchased items without duplication  
  result = removeDuplicatesOnBoughtProducts()
  #Fetch purchased products from tbl_productdetails
  return app_tables.tbl_productdetails.search(tables.order_by("Product", ascending=True),Product=q.any_of(*result),User=anvil.users.get_user())
      
@anvil.server.callable
def addSales(date,product,quantity,amountpaid,customer, balance):
  app_tables.tbl_sales.add_row(Date=date,Product=product,Quantity=quantity,AmountPaid=amountpaid,Customer=customer,Balance=balance,User=anvil.users.get_user(),DateCreated=(datetime.now(anvil.tz.tzlocal()) + timedelta(hours = 3)).strftime("%d-%m-%Y %H:%M:%S") + ' EAT')

@anvil.server.callable
def fetchSales():
  return app_tables.tbl_sales.search(tables.order_by("Date",ascending=False),tables.order_by("Product", ascending=True),User=anvil.users.get_user())

@anvil.server.callable
def updateSales(salesrow,saledate,product,quantity,amountpaid,customer,balance):
  salesrow.update(Date=saledate, Product=product, Quantity=quantity, AmountPaid=amountpaid, Customer=customer, Balance=balance, User=anvil.users.get_user(), DateCreated=(datetime.now(anvil.tz.tzlocal()) + timedelta(hours = 3)).strftime("%d-%m-%Y %H:%M:%S") + ' EAT')
  
@anvil.server.callable
def productsReport():
  
  #Delete old product report details
  for specificRows in app_tables.tbl_productreport.search(User=anvil.users.get_user()):
    specificRows.delete()
  
  #Get product names
  itemsBought = removeDuplicatesOnBoughtProducts()
  
  total_units_bought = 0
  total_units_sold = 0
  total_sales_amount = 0
  
  for products in app_tables.tbl_productdetails.search(tables.order_by("Product", ascending=True),Product=q.any_of(*itemsBought),User=anvil.users.get_user()):
    
    for unitsBought in app_tables.tbl_productpurchase.search(Product=products):
      total_units_bought = total_units_bought + unitsBought['Quantity']
    
    for unitsSold in app_tables.tbl_sales.search(Product=products):
      if unitsSold['Quantity']: #If product was bought and sold
        total_units_sold = total_units_sold + unitsSold['Quantity']
      else:
        total_units_sold = 0
    
    for sale in app_tables.tbl_sales.search(Product=products):
      total_sales_amount = total_sales_amount + sale['AmountPaid']
      
    app_tables.tbl_productreport.add_row(Product=products['Product'], StockBalance=total_units_bought - total_units_sold, TotalUnitsSold=total_units_sold, TotalSales=total_sales_amount, User=anvil.users.get_user())
    
    total_units_bought = 0
    total_units_sold = 0
    stock_balance = 0
    total_sales_amount = 0
  
  return app_tables.tbl_productreport.search(User=anvil.users.get_user())

def removeDuplicatesOnSoldProducts():
  sold_products = []
  
  for items in fetchSales():
    sold_products.append(items['Product']['Product'])
  
  sold_products.sort()
  #print("The sold products are ", sold_products)
  
  #Remove duplicates from list item
  sold_products = list(dict.fromkeys(sold_products))
  
  #print("Duplicates removed", sold_products)
  return sold_products

@anvil.server.callable
def salesReport():
  
  #Delete old product report details
  for specificRows in app_tables.tbl_salesreport.search(User=anvil.users.get_user()):
    specificRows.delete()
  
  
  