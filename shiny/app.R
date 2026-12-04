# Progress & Youth Data Atlas — Shiny starter
# Same tidy data as the web atlas: data/series_long.csv
#   (series_id, books, chapter, title, unit, entity, year, value, source, repo)
# Japan tab reads data/owid_japan_peers.csv plus any long-form CSV you upload
#   (indicator, group, year, value, source) — e.g., exports from the Japanese collaborative review.
# Deploy: shinyapps.io, or shinylive::export(".", "docs") for GitHub Pages (as with Seeing Research Design).

library(shiny)
library(bslib)
library(ggplot2)
library(dplyr)
library(readr)

atlas <- read_csv("data/series_long.csv", show_col_types = FALSE)
jp0   <- read_csv("data/owid_japan_peers.csv", show_col_types = FALSE)
books <- c("All" = "", "Better Angels" = "BA", "Enlightenment Now" = "EN", "Anxious Generation" = "AG")

slopes <- function(d, brk, win) {
  pre  <- filter(d, year >= brk - win, year <= brk)
  post <- filter(d, year >= brk)
  b <- function(x) if (nrow(x) >= 2) unname(coef(lm(value ~ year, data = x))[2]) else NA_real_
  tibble(pre_slope = b(pre), post_slope = b(post),
         at_break = d$value[which.min(abs(d$year - brk))],
         latest = d$value[which.max(d$year)], latest_year = max(d$year)) |>
    mutate(pct_change = 100 * (latest / at_break - 1))
}

ui <- page_navbar(
  title = "Progress & Youth Data Atlas",
  theme = bs_theme(bg = "#fbfbf2", fg = "#13242e", primary = "#d6127e", base_font = font_google("Overpass")),
  nav_panel("Three books",
    layout_sidebar(
      sidebar = sidebar(
        selectInput("book", "Book", books),
        uiOutput("series_ui"), uiOutput("ent_ui"),
        checkboxInput("logy", "Log scale"), checkboxInput("index", "Index to first common year = 100")
      ),
      card(card_header(textOutput("ttl")), plotOutput("p1", height = 460), uiOutput("meta"))
    )),
  nav_panel("Japan workbench",
    layout_sidebar(
      sidebar = sidebar(
        fileInput("up", "Add long-form CSV", accept = ".csv"),
        uiOutput("jind_ui"),
        numericInput("brk", "Break year", 2012), numericInput("win", "Window before break", 8, min = 2)
      ),
      card(plotOutput("p2", height = 460), tableOutput("tab"))
    ))
)

server <- function(input, output, session) {
  sub <- reactive(if (input$book == "") atlas else filter(atlas, grepl(input$book, books)))
  output$series_ui <- renderUI({
    s <- distinct(sub(), series_id, title)
    selectInput("sid", "Indicator", setNames(s$series_id, s$title), selected = if ("lifeexp" %in% s$series_id) "lifeexp")
  })
  cur <- reactive({ req(input$sid); filter(atlas, series_id == input$sid) })
  output$ent_ui <- renderUI({
    e <- sort(unique(cur()$entity))
    def <- intersect(c("World", "Japan", "United States", "South Korea", "United Kingdom"), e)
    selectizeInput("ent", "Countries / regions", e, selected = if (length(def)) def else head(e, 5), multiple = TRUE)
  })
  output$ttl <- renderText(cur()$title[1])
  output$p1 <- renderPlot({
    d <- filter(cur(), entity %in% input$ent); req(nrow(d) > 0)
    if (input$index) {
      y0 <- max(tapply(d$year, d$entity, min))
      d <- d |> filter(year >= y0) |> group_by(entity) |> mutate(value = 100 * value / first(value)) |> ungroup()
    }
    p <- if (length(unique(d$year)) == 1) {
      ggplot(d, aes(reorder(entity, value), value)) + geom_col(fill = "#d6127e") + coord_flip() + labs(x = NULL, y = d$unit[1])
    } else {
      g <- ggplot(d, aes(year, value, colour = entity, linewidth = entity == "Japan")) + geom_line() +
        scale_linewidth_manual(values = c(`TRUE` = 1.4, `FALSE` = .8), guide = "none") +
        labs(x = NULL, y = if (input$index) "Index" else d$unit[1], colour = NULL)
      if (input$logy) g <- g + scale_y_log10()
      g
    }
    p + theme_minimal(base_size = 15) + theme(legend.position = "bottom")
  })
  output$meta <- renderUI(tags$p(tags$b("Source: "), cur()$source[1], " · ", tags$a(href = cur()$repo[1], "data file"), " · ", cur()$chapter[1]))

  jp <- reactiveVal(jp0)
  observeEvent(input$up, jp(bind_rows(read_csv(input$up$datapath, show_col_types = FALSE), jp())))
  output$jind_ui <- renderUI(selectInput("jind", "Indicator", unique(jp()$indicator), selected = "Suicide rate, female, age-standardised"))
  jd <- reactive({ req(input$jind); filter(jp(), indicator == input$jind) })
  output$p2 <- renderPlot({
    ggplot(jd(), aes(year, value, colour = group)) + geom_line(linewidth = 1) + geom_point() +
      geom_vline(xintercept = input$brk, colour = "#a8551b", linewidth = 1) +
      geom_smooth(data = \(d) filter(d, year >= input$brk - input$win, year <= input$brk), method = "lm", se = FALSE, linetype = 2) +
      geom_smooth(data = \(d) filter(d, year >= input$brk), method = "lm", se = FALSE, linetype = 2) +
      labs(x = NULL, y = NULL, colour = NULL, caption = paste("Source:", paste(unique(jd()$source), collapse = "; "))) +
      theme_minimal(base_size = 15) + theme(legend.position = "bottom")
  })
  output$tab <- renderTable(jd() |> group_by(group) |> group_modify(~ slopes(.x, input$brk, input$win)) |> ungroup(), digits = 3)
}

shinyApp(ui, server)
