//first we will create a shared resource and mutex
#include <iostream>
#include <thread>
#include <mutex>
#include <vector>
using namespace std;

class SharedResource{
    private:
        mutex m;
        int increment = 0;
    public:
        void modify(){
            lock_guard<mutex> lock(m); 
            increment++;
        }
        int geIncrementtValue(){
            return increment;
        }
};

int main()
{
    SharedResource resource;
    
    thread t1(&SharedResource::modify, &resource);
    thread t2(&SharedResource::modify, &resource);

    t1.join();
    t2.join();

    cout << "Final increment value: " << resource.geIncrementtValue();
    
}