// CampusConnect C++ event rules module.
// Compile locally: g++ -std=c++17 cem_engine.cpp -o cem_engine
#include <algorithm>
#include <string>
#include <vector>
struct Event { std::string name; int capacity; int registrations; };
bool validEvent(const Event& e) {
    return e.name.size() >= 2 && e.capacity > 0 &&
           e.registrations >= 0 && e.registrations <= e.capacity;
}
bool canRegister(const Event& e, const std::string& roll,
                 const std::vector<std::string>& registered) {
    return validEvent(e) && !roll.empty() && e.registrations < e.capacity &&
           std::find(registered.begin(), registered.end(), roll) == registered.end();
}
double attendancePercentage(int present, int total) {
    if (total <= 0 || present < 0 || present > total) return 0.0;
    return 100.0 * present / total;
}
