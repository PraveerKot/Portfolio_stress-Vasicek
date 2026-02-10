
import json, os
import matplotlib.pyplot as plt

def main():
    with open('out/summary.json') as f:
        s = json.load(f)
    plt.figure()
    plt.bar(['VaR99','ES99','Mean'], [s['VaR99'], s['ES99'], s['mean']])
    plt.title(f"Loss Metrics — {s['scenario']}")
    plt.ylabel('USD')
    os.makedirs('out', exist_ok=True)
    plt.savefig('out/metrics.png', bbox_inches='tight')

if __name__ == '__main__':
    main()
