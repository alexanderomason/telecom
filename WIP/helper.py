import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.metrics import confusion_matrix, accuracy_score, f1_score, precision_score, recall_score, average_precision_score, roc_auc_score
from sklearn.model_selection import StratifiedKFold, KFold, TimeSeriesSplit, train_test_split
from sklearn.preprocessing import MinMaxScaler, StandardScaler, PowerTransformer
from sklearn.metrics import roc_auc_score
from sklearn.linear_model import LogisticRegression
from mlxtend.plotting import plot_confusion_matrix
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.ensemble import GradientBoostingRegressor, GradientBoostingClassifier
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler
from sklearn.preprocessing import OneHotEncoder
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import GridSearchCV
from sklearn.ensemble import AdaBoostClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.ensemble import VotingClassifier
from sklearn.ensemble import BaggingClassifier
from imblearn.over_sampling import RandomOverSampler,SMOTE,SMOTENC
from imblearn.under_sampling import RandomUnderSampler

from sklearn.model_selection import RepeatedStratifiedKFold
from sklearn.model_selection import ShuffleSplit
from sklearn.model_selection import train_test_split, GridSearchCV, RandomizedSearchCV
from sklearn.model_selection import cross_val_score
from sklearn.metrics import make_scorer

from collections import Counter
import time
import warnings


def performance_result(y_true, y_pred):
    '''an automated confusion matrix plotter with a selection of classifier metrics'''
    confusion_matrix_plot(y_true, y_pred)
    tn, fp, fn, tp = confusion_matrix(y_true, y_pred).ravel()
    print('FP rate=FP/(FP+TN): ',"{:.4f}".format(fp/((fp+tn))))
    print('Precision=TP/(TP+FP) : ', "{:.4f}".format(precision_score(y_true, y_pred)))
    print('Recall=TP/(TP+FN) : ', "{:.4f}".format(recall_score(y_true, y_pred)))
    print('AUC-PR: ', "{:.4f}".format(average_precision_score(y_true, y_pred)))
    print('f1-score: ', "{:.4f}".format(f1_score(y_true, y_pred)))
    print('roc_auc: ', "{:.4f}".format(roc_auc_score(y_true, y_pred)))
    print('Accuracy: ', "{:.4f}".format(accuracy_score(y_true, y_pred))) 
    
def confusion_matrix_plot(y_true, y_pred):
    plt.rcParams['font.size'] = '12'
    fig, ax = plot_confusion_matrix(conf_mat=confusion_matrix(y_true, y_pred),
                                    show_absolute=True,
                                    show_normed=True,
                                    figsize=(4, 4))
    fig.suptitle('Confusion Matrix', fontsize=16)
    plt.show() 

