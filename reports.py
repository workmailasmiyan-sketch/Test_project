class BaseReport:
    name = None

    def generate(self, data):
        raise NotImplementedError


class ClickbaitReport(BaseReport):
    name = "clickbait"

    def generate(self, data):
        result = []

        for row in data:
            if row["ctr"] > 15 and row["retention_rate"] < 40:
                result.append({
                    "title": row["title"],
                    "ctr": row["ctr"],
                    "retention_rate": row["retention_rate"],
                })

        return sorted(result, key=lambda x: x["ctr"], reverse=True)


REPORTS = {
    ClickbaitReport.name: ClickbaitReport,
}