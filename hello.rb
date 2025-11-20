#!/usr/bin/env ruby

# Simple Ruby script demonstration
class Greeter
  def initialize(name)
    @name = name
  end

  def greet
    puts "Hello, #{@name}!"
    puts "Ruby version: #{RUBY_VERSION}"
    puts "Today is: #{Time.now.strftime('%Y-%m-%d %H:%M:%S')}"
  end

  def calculate_factorial(n)
    return 1 if n <= 1
    (2..n).reduce(:*)
  end
end

# Run the script
greeter = Greeter.new("User")
greeter.greet

puts "\nCalculating factorial of 5:"
puts "5! = #{greeter.calculate_factorial(5)}"

# Demonstrate some Ruby features
numbers = [1, 2, 3, 4, 5]
puts "\nArray operations:"
puts "Numbers: #{numbers}"
puts "Squared: #{numbers.map { |n| n**2 }}"
puts "Sum: #{numbers.sum}"
