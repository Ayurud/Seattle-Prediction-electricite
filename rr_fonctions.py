import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.colors as colors


def calculer_q25(serie):
    return serie.quantile(0.25)


def calculer_q75(serie):
    return serie.quantile(0.75)