#include <iostream>
#include <vector>
#include <random>
#include <numeric>
#include <thread>
#include <chrono>
#include <iomanip>
using namespace std;

double calculate_sma(const vector<double>& prices, int n) {
    if (prices.size() < n) return prices.back();
    double sum = 0;
    for (int i = 0; i < n; i++) sum += prices[prices.size() - 1 - i];
    return sum / n;
}

int main() {
    random_device rd;
    mt19937 gen(rd());
    normal_distribution<> d(0, 2.0);

    vector<double> prices;
    double current_price = 100.0;
    double cash = 10000.0;
    int shares = 0;

    while (true) {
        double noise = d(gen);
        current_price += noise;
        if (current_price < 10) current_price = 10;
        prices.push_back(current_price);

        double sma_fast = calculate_sma(prices, 10);
        double sma_slow = calculate_sma(prices, 30);
        string signal = "HOLD";
    
        if (sma_fast > sma_slow && sma_fast - sma_slow < 1.0 && cash > current_price) {
            shares++;
            cash -= current_price;
            signal = "BUY";
        } else if (sma_fast < sma_slow && sma_slow - sma_fast < 1.0 && shares > 0) {
            cash += current_price;
            shares--;
            signal = "SELL";
        }
        double portfolio_value = cash + (shares * current_price);

        cout << fixed << setprecision(2);
        cout << current_price << " ";
        cout << sma_fast << " ";
        cout << sma_slow << " ";
        cout << signal << " ";
        cout << portfolio_value << endl;
        this_thread::sleep_for(chrono::milliseconds(100));
    }
    return 0;
}
