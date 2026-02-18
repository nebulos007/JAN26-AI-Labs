def calculate_total_sales(filename):

import csv

class SalesAnalyzer:
	"""
	A class to analyze sales data from a CSV file.
	Initialized with a filename, provides methods to load data,
	calculate total sales, and find the top-selling product.
	"""

	def __init__(self, filename):
		"""
		Initialize the SalesAnalyzer with the path to a CSV file.
		:param filename: Path to the sales data CSV file.
		"""
		self.filename = filename
		self.data = []

	def load_data(self):
		"""
		Load sales data from the CSV file into memory.
		Assumes columns: 'product_name', 'price', 'quantity'.
		"""
		with open(self.filename, mode='r') as file:
			csv_reader = csv.DictReader(file)
			self.data = [row for row in csv_reader]

	def calculate_total_sales(self):
		"""
		Calculate the total sales value from the loaded data.
		:return: Total sales as a float.
		"""
		total = 0.0
		for row in self.data:
			price = float(row['price'])
			quantity = int(row['quantity'])
			total += price * quantity
		return total

	def find_top_product(self):
		"""
		Find the product with the highest total sales (price * quantity).
		:return: Tuple of (product_name, total_sales) for the top product.
		"""
		product_sales = {}
		for row in self.data:
			name = row['product_name']
			sales = float(row['price']) * int(row['quantity'])
			if name in product_sales:
				product_sales[name] += sales
			else:
				product_sales[name] = sales
		if not product_sales:
			return None, 0.0
		top_product = max(product_sales.items(), key=lambda x: x[1])
		return top_product


if __name__ == "__main__":
	sales_data_file = 'sales_data.csv'
	analyzer = SalesAnalyzer(sales_data_file)
	analyzer.load_data()
	total_sales = analyzer.calculate_total_sales()
	print(f"Total sales from {sales_data_file}: ${total_sales:.2f}")
	product, sales = analyzer.find_top_product()
	if product:
		print(f"Top product: {product} with sales of ${sales:.2f}")
	else:
		print("No sales data available.")
