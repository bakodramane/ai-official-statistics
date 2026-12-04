# frozen_string_literal: true
# Print a CSV inventory of every post and page as Jekyll itself resolves it,
# so URL maps and checks never re-implement permalink rules.
#   bundle exec ruby scripts/jekyll_inventory.rb [config1,config2] [source_dir] > inventory.csv
# Pass --future as a further argument to include future-dated posts.
require "csv"
require "jekyll"

configs = (ARGV[0] || "_config.yml").split(",")
overrides = { "config" => configs, "quiet" => true }
overrides["source"] = ARGV[1] if ARGV[1] && !ARGV[1].start_with?("--")
overrides["future"] = true if ARGV.include?("--future")
site = Jekyll::Site.new(Jekyll.configuration(overrides))
site.reset
site.read

puts CSV.generate_line(%w[kind source_path url id lang translation_key date title sitemap])
site.posts.docs.sort_by(&:relative_path).each do |doc|
  puts CSV.generate_line([
    "post", doc.relative_path, doc.url, doc.id, doc.data["lang"] || "en",
    doc.data["translation_key"], doc.date.strftime("%F"), doc.data["title"],
    doc.data["sitemap"] != false
  ])
end
site.pages.sort_by(&:path).each do |page|
  next unless page.html? || page.url.end_with?("/")
  puts CSV.generate_line([
    "page", page.path, page.url, nil, page.data["lang"] || "en",
    page.data["translation_key"], nil, page.data["title"], page.data["sitemap"] != false
  ])
end
