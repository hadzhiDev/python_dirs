class News:
    title = None
    description = None
    visit = 0

    def __init__(self, title, description, visit):
        self.title = title
        self.description = description
        self.visit = visit

    def __str__(self):
        return f'{self.title} - {self.visit}'

class NewsList:
    array_news = []

    def add_news(self, news):
        size_news = len(self.array_news)
        if size_news > 0:
            self.array_news.insert(0, news)
        else:
            self.array_news.append(news)

    def show_news(self):
        for news in self.array_news:
            print(news)

    def news_read(self, number):
        if 0 <= number < len(self.array_news):
            detail_news = self.array_news[number]
            detail_news.visit = detail_news.visit + 1

news = NewsList()
news.add_news(News(title="Prolab", description="Number 1 It Academy", visit=0))
news.add_news(News(title="League Champion", description="Best tournament", visit=5))
news.show_news()
news.news_read(0)
news.news_read(0)
news.news_read(0)
news.show_news()