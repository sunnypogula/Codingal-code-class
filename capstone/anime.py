import matplotlib.pyplot as plt
weights = [ 2.5,3.0,4.5,5.0,6.5,7.0,8.0,9.5]
heights =  [ 20,22,25,27,40,45,48]
labels =  ['cat','cat','cat','cat','dog','dog','dog','dog']

for w, h, i in zip(weights,heights,labels):
   print(w,'kg',h,'cn > =',i)
def rule_based_classifier(weights,heights):
    if weights < 5 and heights < 30:
        return 'cat'
    else:
        return 'dog'

print(rule_based_classifier(4.5,25))
print(rule_based_classifier(9.0,42))
cats_weights_avg = (2.5 + 3.0 + 4.5 + 5.0 )/4
cats_heights_avg = (20+22+25+27 )/4
dog_weights_avg = (6.5+7.0+8.0+9.5)/4
dog_heights_avg = (40+42+45+48 )/4
print('Average cat:',cats_weights_avg,'kg,',cats_heights_avg,'cn')
print('Average dog:',dog_weights_avg,'kg,',dog_heights_avg,'cn')

def ai_classifier(weight,height):
    distance_to_cat = abs(weight - cats_weights_avg) + abs(height- cats_heights_avg)
    distance_to_dog = abs(weight - dog_weights_avg) + abs(height - dog_heights_avg)
    if distance_to_cat < distance_to_dog:
        return 'cat'
    else:
        return 'dog'
new_animals = [(5.2, 29), (6.8, 33), (4.8, 31)]
for w, h in new_animals:
    rule_pred = rule_based_classifier(w, h)
    ai_pred = ai_classifier(w, h)
    print(f'{w} kg, {h} cm -> rule says {rule_pred}, AI says {ai_pred}')
plt.figure(figsize=(6, 5))
colors = ['orange' if i == 'cat' else 'steelblue' for i in labels]
plt.scatter(weights, heights, c=colors, s=80, label='training data')
for w, h in new_animals:
    plt.scatter(w, h, c='red', marker='x', s=100)
plt.xlabel('Weight (kg)')
plt.ylabel('Height (cm)')
plt.title('Cat vs Dog: training data and new animals (red x)')
plt.show()