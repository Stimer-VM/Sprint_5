from data import Data

class TestBrowser:
    def test_open_stellar_burgers(self, driver):

        driver.get(
            Data.STELLAR_URL
        )
        
        assert "Stellar Burgers" in driver.title