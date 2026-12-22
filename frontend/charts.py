
from frontend.constants import (
    CHART_BACKGROUND,
    CHART_PRIMARY,
    CHART_SECONDARY,
    CHART_TEXT,
    CHART_GRID,
    CHART_PALETTE
)


def apply_chart_layout(
    figure,
    title=None,
    height=420,
    showlegend=True,
    margin=None
):

    if margin is None:

        margin = dict(
            l=80,
            r=40,
            t=70,
            b=65
        )

    figure.update_layout(

        title=dict(
            text=title,
            x=0.5,
            xanchor="center",
            font=dict(size=17)
        ),

        paper_bgcolor=CHART_BACKGROUND,

        plot_bgcolor=CHART_BACKGROUND,

        font=dict(
            color=CHART_TEXT,
            size=13,
            family="Arial, sans-serif"
        ),

        colorway=CHART_PALETTE,

        height=height,

        margin=margin,

        showlegend=showlegend,

        legend=dict(
            orientation="h",
            x=0.5,
            xanchor="center",
            y=-0.18
        ),

        hoverlabel=dict(
            bgcolor=CHART_BACKGROUND,
            bordercolor=CHART_GRID,
            font=dict(
                color=CHART_TEXT,
                size=13
            )
        )
    )

    figure.update_xaxes(
        gridcolor=CHART_GRID,
        linecolor=CHART_GRID,
        zeroline=False,
        automargin=True,
        title_standoff=15
    )

    figure.update_yaxes(
        gridcolor=CHART_GRID,
        linecolor=CHART_GRID,
        zeroline=False,
        automargin=True,
        title_standoff=15
    )

    return figure


def apply_bar_labels(
    figure,
    position="outside"
):

    figure.update_traces(
        selector=dict(type="bar"),
        textposition=position,
        textangle=0,
        cliponaxis=False,
        textfont=dict(
            color=CHART_TEXT,
            size=13
        )
    )

    return figure


def apply_horizontal_bar_layout(
    figure,
    maximum
):

    figure.update_xaxes(
        range=[
            0,
            max(float(maximum), 1) * 1.20
        ],
        rangemode="tozero"
    )

    figure.update_yaxes(
        autorange="reversed",
        showgrid=False,
        automargin=True
    )

    return figure
