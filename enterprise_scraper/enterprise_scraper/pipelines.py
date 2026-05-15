import re
from itemadapter import ItemAdapter


class EnterpriseScraperPipeline:
    """
    Data Engineering Pipeline.
    Cleans and normalizes extracted raw data on the fly before exporting.
    """

    def process_item(self, item: dict, spider: object) -> dict:
        adapter = ItemAdapter(item)

        # 1. Clean Price: Remove currency symbol and convert to float
        if adapter.get("price"):
            price_str = adapter["price"].replace("£", "").strip()
            try:
                adapter["price"] = float(price_str)
            except ValueError:
                adapter["price"] = 0.0

        # 2. Clean Availability: Remove extra whitespaces and newline characters
        if adapter.get("availability"):
            raw_text = "".join(adapter["availability"])
            clean_text = re.sub(r"\s+", " ", raw_text).strip()
            adapter["availability"] = clean_text

        # 3. Clean Rating: Extract just the word (e.g., 'star-rating Three' -> 'Three')
        if adapter.get("rating"):
            rating_class = adapter["rating"].replace("star-rating", "").strip()
            adapter["rating"] = rating_class

        return item
