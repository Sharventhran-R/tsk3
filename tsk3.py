from sklearn.metrics import mean_absolute_error

# Predict scores on test data
y_pred = model.predict(X_test)

# Calculate Mean Absolute Error
mae = mean_absolute_error(y_test, y_pred)
print(f"Mean Absolute Error: {mae:.2f} points")

# Compare actual and predicted scores
results = pd.DataFrame({
    'Actual': y_test,
    'Predicted': y_pred
})

print(results)

# Predict score for a new student who studied 4.5 hours
new_hours = [[4.5]]
predicted_score = model.predict(new_hours)

print(f"\nPredicted score for 4.5 hours: {predicted_score[0]:.2f}")
