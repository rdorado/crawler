from pathlib import Path
from datetime import datetime

import scrapy

class Site:
    def __init__(self, name, url, domain, country, city):
        self.name = name
        self.url = url
        self.country = country
        self.city = city
        self.domain = domain

    def get_subdir(self):
        now = datetime.now()
        date = now.strftime("%Y%m%d")
        return f"{self.country}/{self.city}/{self.name}/{date}"


class SiteManager:

    def __init__(self, sites):
        self.sites = sites
        self.domain_site = {s.domain:s for s in sites}

    def add_site(self, site):
        self.sites.append(site)

    def get_sites(self):
        return self.sites
    
    def get_site_by_domain(self, domain):
        return self.domain_site.get(domain, None)
    
class QuotesSpider(scrapy.Spider):
    name = "quotes"
    datadir = "../../data/raw/html"

    sites = SiteManager([
        #Site("eltiempo", "https://www.eltiempo.com/", "www.eltiempo.com", "colombia", "nacional"),
        #Site("elespectador", "https://www.elespectador.com/", "www.elespectador.com", "colombia", "nacional"),
        #Site("quotes", "http://quotes.toscrape.com/", "quotes.toscrape.com", "test", "test"),

        Site("eluniversal", "https://www.eluniversal.com.mx", "www.eluniversal.com.mx", "mexico", "nacional"),
        
    ])

    async def start(self):
        for site in self.sites.get_sites():
            yield scrapy.Request(url=site.url, callback=self.parse)

    def parse(self, response):
        domain = response.url.split("/")[2]
        site = self.sites.get_site_by_domain(domain)
        subdir = site.get_subdir()

        Path(f"{self.datadir}/{subdir}").mkdir(parents=True, exist_ok=True)

        filename = f"{self.datadir}/{subdir}/{site.name}-main.html"
        Path(filename).write_bytes(response.body)
        self.log(f"Saved file {filename}")

        # Follow the link to the next page, if it exists
        for next_page in response.css('a::attr(href)'):
            self.log(f"Next page: {next_page}")
            yield response.follow(next_page, callback=self.store)


    def store(self, response):
        page = response.url.split("/")[-2]

        domain = response.url.split("/")[2]
        site = self.sites.get_site_by_domain(domain)
        if not site:
            self.log(f"Unknown site for url: {response.url}, domain: {domain}")
            return  

        subdir = site.get_subdir()

        if site.domain != domain:
            self.log(f"Ignoring external url: {response.url}, site.domain: {site.domain}, domain {domain}")
            return

        filename = f"{self.datadir}/{subdir}/{page}.html"
        Path(filename).write_bytes(response.body)
        self.log(f"Saved file {filename}")
