import matplotlib.pyplot as plt

# Data to plot
labels = ['Training (70%)', 'Validation (15%)', 'Test (15%)']
sizes = [70, 15, 15]
colors = ['#4F81BD', '#F79646', '#9BBB59']
explode = (0.05, 0.05, 0.05)  # Slightly separate each slice

plt.figure(figsize=(6, 6))
plt.pie(sizes, explode=explode, labels=labels, colors=colors, autopct='%1.0f%%',
        shadow=True, startangle=140, textprops={'fontsize': 14})
plt.title('Dataset Split: Training, Validation, Test', fontsize=16)
plt.tight_layout()
plt.savefig('dataset_split_pie_chart.png')
plt.show()
