---
title: 'Landscape change analysis with MOLUSCE - methods and algorithms'
created: 2013-09-02
authors:
  - name: 'Dmitry Kolesov'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=6597'
---

This article describes algorithms and math used for QGIS MOLUSCE plugin.

The plugin can be installed from [QGIS Python Plugins Repository](http://plugins.qgis.org/plugins/molusce/).

Source code of the plugin is [hosted on github](https://github.com/nextgis/molusce).

A simple user guide can be installed with the plugin or [viewed on github](https://github.com/nextgis/molusce/blob/master/doc/en/QuickHelp.pdf?raw=true).

<table bgcolor="Lightblue">
<tbody><tr>
<td>Создано в
</td>
<td><a href="http://nextgis.ru" rel="nofollow"><img alt="Nextgis.png" src="/images/wiki/_shared/Nextgis.png" decoding="async" width="100" height="33"></a>
</td>
<td>Веб ГИС для вашей организации по доступной цене
</td></tr></tbody></table>

The plugin is developed by NextGIS in cooperation with [Asia Air Survey](http://www.asiaairsurvey.com/), Japan.

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 Terminology used in this document](#Terminology_used_in_this_document)
- [2 General structure of the plugin](#General_structure_of_the_plugin)
- [3 Utility modules](#Utility_modules)
  - [3.1 Data Provider](#Data_Provider)
  - [3.2 Sampler](#Sampler)
    - [3.2.1 Initialization of sampling procedure](#Initialization_of_sampling_procedure)
      - [3.2.1.1 Dummy coding](#Dummy_coding)
      - [3.2.1.2 Normalization](#Normalization)
    - [3.2.2 Description of the sampling process](#Description_of_the_sampling_process)
  - [3.3 Cross Tabulation](#Cross_Tabulation)
- [4 Algorithmic modules](#Algorithmic_modules)
  - [4.1 Area Analysis](#Area_Analysis)
  - [4.2 Modeling](#Modeling)
    - [4.2.1 Data types and initialization procedures](#Data_types_and_initialization_procedures)
    - [4.2.2 Multilayer perceptron](#Multilayer_perceptron)
    - [4.2.3 Logistic regression](#Logistic_regression)
    - [4.2.4 Weight of evidence](#Weight_of_evidence)
    - [4.2.5 Multi criteria evaluation](#Multi_criteria_evaluation)
  - [4.3 Simulation](#Simulation)
  - [4.4 Validation](#Validation)
    - [4.4.1 Kappa](#Kappa)
    - [4.4.2 Error budget](#Error_budget)
    - [4.4.3 Error map](#Error_map)
      - [4.4.3.1 Two maps comparison case](#Two_maps_comparison_case)
    - [4.4.4 Three map comparison case](#Three_map_comparison_case)
- [5 Special topics](#Special_topics)
  - [5.1 Memory Usage](#Memory_Usage)

## <a id="Terminology_used_in_this_document"></a>Terminology used in this document

- *MOLUSCE* is a QGIS plugin for Land Use Change Evaluation. MOLUSCE abbreviation stands for Methods Of Land Use Chande Evaluation. Briefly, the plugin implements the following process:

1. Takes raster of land use categories for time period A (past), raster of land use categories for the time period B (present) and rasters of explanatory variables or factors.
2. Trains a model that predicts land use changes from past to present.
3. Predicts future land use changes using derived model, current state of land use and current factors.

- *Model* is an algorithm that is used for prediction of land use changes (*transitions*).
- *State raster* is one-band raster where each pixel is assigned with landuse category.
- *Input state raster* is one-band raster describing the past.
- *Output state raster* is one-band raster describing present. It is the desired result of prediction for model (a user trains the model to predict (input raster, factors) -\> output raster).
- *Factor raster* is a raster of explanatory variables. The rasters can be one-band or multi-band.
- *Transition class* or simple 'transition' is a information about land use change. Every change (for example forest -\> non-forest) can be viewed as a transition of land use categories (encoded as pixels) from *Input state raster* to *Output state raster*.
- *Change map* is a integer one-band raster that stores information about *transitions*. Category values of change map are mapped one-to-one to transition classes.

## <a id="General_structure_of_the_plugin"></a>General structure of the plugin

MOLUSCE consists of several parts. The most important are:

- GUI modules - implement user interface
- Utility modules
  - Data Provider - provides procedures for reading/writing raster data and similar utility functions
  - Cross Tabulation - provides functions for creating contingency tables
  - Sampler - provides sampling procedure
- Algorithmic modules:
  - Area Analysis - provides procedures to calculate amount change between states, create change maps
  - Modeling - provides submodules for modeling relation between input-output data
  - Simulation - provides procedure of land change simulation
  - Validation - provides statistic functions and procedures for validation of simulation result

This manual gives general overview of the modules. The description is valid for structure of plugin version 3.x.x

## <a id="Utility_modules"></a>Utility modules

Utility modules are called from other modules of the plugin. The most important utility modules such as `DataProvider` and `Sampler` are discussed in this section.

### <a id="Data_Provider"></a>Data Provider

This module provides data structure for internal storing of raster data. It uses [numpy masked arrays](http://docs.scipy.org/doc/numpy/reference/maskedarray.html) as data store. Data Provider provides methods for:

- Creation and storing rasters: reading data from file and manage no-data values, creating new rasters, saving data.
- Access to the data and data manipulation: Read particular raster band, replace a band by new array of pixels, get statistics of raster's bands, normalize the data for particular algorithm, reads geometry and geography related information from the raster variable, etc.
- Comparing geodata objects: check raster sizes, projections and geo transform objects between rasters.

### <a id="Sampler"></a>Sampler

`Sampler` is the module that performs sampling procedure. A sample is a set of input data and corresponding output data that has to be predicted via a model.

#### <a id="Initialization_of_sampling_procedure"></a>Initialization of sampling procedure

Sampling procedure is used by Logistic regression and Multilayer perceptron predictors. This procedure collects samples that are used during fitting of the model. But `Sampler` collects transformed data, because usually the transformation allows achieve better fitting. MOLUSCE uses two transformations:

- Dummy coding for categorical variables.
- Normalization for continuous and ordered variables.

##### <a id="Dummy_coding"></a>Dummy coding

As the initial state raster and change map are categorical, each of them must be transformed to set of independent variables. To do that the plugin uses dummy coding - a categorical variable of N levels is divided into N-1 dummy variables. For example, for 4 classes land use map (Agriculture, Forest, Urban, Water), we have to use 3 dummy variables:

|  | Dummy 1 | Dummy 2 | Dummy 3 |
| --- | --- | --- | --- |
| Agriculture | 0 | 0 | 1 |
| Forest | 0 | 1 | 0 |
| Urban | 1 | 0 | 0 |
| Water | 0 | 0 | 0 |

One row (in this case Water) consists of zeros. It is important because otherwise the dummy variables became linear-dependent. The condition of linear independence of data is crucial for Logistic regression and strongly recommended for Multilayer Percepton.

##### <a id="Normalization"></a>Normalization

The next stage of initialization procedure is normalization of factor data. Usually normalization allows to achieve more efficient training and more accurate prediction result. Plugin uses linear normalization:

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle X_{n}={\frac {X-m_{x}}{\sigma _{x}}}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msub><mi>X</mi><mrow class="MJX-TeXAtom-ORD"><mi>n</mi></mrow></msub><mo>=</mo><mrow class="MJX-TeXAtom-ORD"><mfrac><mrow><mi>X</mi><mo>−</mo><msub><mi>m</mi><mrow class="MJX-TeXAtom-ORD"><mi>x</mi></mrow></msub></mrow><msub><mi>σ</mi><mrow class="MJX-TeXAtom-ORD"><mi>x</mi></mrow></msub></mfrac></mrow></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle X&#95;{n}={&#92;frac {X-m&#95;{x}}{&#92;sigma &#95;{x}}}}</annotation></semantics></math></span><img src="/images/wiki/_math/74698ea2f644e3891aee21b3c0691b938c68e776.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -2.171ex; width:15.111ex; height:5.509ex;" alt="{\displaystyle X_{n}={\frac {X-m_{x}}{\sigma _{x}}}}"></span>

where *X* is a variable, <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle X_{n}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msub><mi>X</mi><mrow class="MJX-TeXAtom-ORD"><mi>n</mi></mrow></msub></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle X&#95;{n}}</annotation></semantics></math></span><img src="/images/wiki/_math/72a8564cedc659cf2f95ae68bc5de2f5207a3285.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.671ex; width:3.143ex; height:2.509ex;" alt="{\displaystyle X_{n}}"></span> is normalized variable, <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle m_{x}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msub><mi>m</mi><mrow class="MJX-TeXAtom-ORD"><mi>x</mi></mrow></msub></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle m&#95;{x}}</annotation></semantics></math></span><img src="/images/wiki/_math/4cb57f58df35d05556b4050bc309bb0852aa64f1.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.671ex; width:3.213ex; height:2.009ex;" alt="{\displaystyle m_{x}}"></span> is mean of *X* and <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle {\sigma _{x}}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mrow class="MJX-TeXAtom-ORD"><msub><mi>σ</mi><mrow class="MJX-TeXAtom-ORD"><mi>x</mi></mrow></msub></mrow></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle {&#92;sigma &#95;{x}}}</annotation></semantics></math></span><img src="/images/wiki/_math/11a85fcba9418f0ff4df1d87a72ec954f074be42.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.671ex; width:2.5ex; height:2.009ex;" alt="{\displaystyle {\sigma _{x}}}"></span> is standard deviation of *X*.

#### <a id="Description_of_the_sampling_process"></a>Description of the sampling process

`Sampler` works with single pixels and a neighborhood of pixels. This means that a user can take into account a set of pixels around current pixel. The implementation of the algorithm uses Moore neighborhood. For example, if the user sets up 1-size neighborhood then sampling procedure reads the current pixel and all pixels located in immediate vicinity (3x3 window size). If the user set up 2-size neighborhood then sampling procedure reads the current pixel and all pixels located in 5x5 window size and so on. Every neighborhood is stored as vector (9 elements, 25 elements and so on). Sampling is performed for every input raster (initial state raster and factors).

Thus a sample contains:

- coordinates of the pixel,
- input data (consists of 2 parts):
  - state pixel vector is the neighborhood that is read from 1-band raster, this raster contains initial states (categories). The raster is divided into set of dummy variables before sampling (see below).
  - factor pixel vectors are the neighborhoods extracted from factor rasters (they can be multiband).
- output data is read from 1-band raster, this raster contains final states.

There are several sampling modes:

- "All". This mode extracts information for all pixels of the input and output rasters. Among other methods this mode of sampling needs the biggest amount of RAM and CPU time.
- "Random". This mode extracts information for randomly selected samples: if raster has N pixels, then the every pixel has 1/N probability of being selected.
- "Stratified". This mode randomly undersamples major categories (large areas) and/or oversamples minor categories (small areas). If C is desired count of samples and K is number of output categories, then the sampling procedure select K random groups of pixels of equal size C/K. Every group will contain pixels of one certain category.

### <a id="Cross_Tabulation"></a>Cross Tabulation

Cross Tabulation is a module that is used in several places of the workflow. The main purpose of the module is to create contingency tables. For example it is used during creating of transition matrix. In this case the method calculates transition statistic -- how many pixels has been changed. The result is the table:

|  | Category 1 | Category 2 | ... | Category N |
| --- | --- | --- | --- | --- |
| Category 1 | Count of unchanged pixels of Category 1 | Count of transition Category 1 - \> Category 2 | ... | Count of transition Category 1 - \> Category N |
| Category 2 | Count of transition Category 2 - \> Category 1 | Count of unchanged pixels of Category 2 | ... | Count of transition Category 2 - \> Category N |
| ... | ... | ... | ... | ... |
| Category N | Count of transition Category N - \> Category 1 | Count of transition Category N - \> Category 2 | ... | Count of unchanged pixels of Category N |

## <a id="Algorithmic_modules"></a>Algorithmic modules

### <a id="Area_Analysis"></a>Area Analysis

The main purpose of area analysis module is change map calculation. The module uses the next scheme of transition encoding:

|  | Category 1 | Category 2 | ... | Category N |
| --- | --- | --- | --- | --- |
| Category 1 | 0 | 1 | ... | N -1 |
| Category 2 | N | N + 1 | ... | 2N -1 |
| ... | ... | ... | ... | ... |
| Category N | (N-1)\*N | (N-1)\*N + 1 | ... | N\*N -1 |

For example, if in the state rasters category "Forest" coded as "3", category "Non-forest" coded as "2", then transition "forest" -\> "non-forest" in the change map will be coded as "7".

For example, for 4 classes (N=4), there are 4\*4=16 possible transitions:

|  | Agriculture | Forest | Urban | Water |
| --- | --- | --- | --- | --- |
| Agriculture | 0 | 1 | 2 | 3 |
| Forest | 4 | 5 | 6 | 7 |
| Urban | 8 | 9 | 10 | 11 |
| Water | 12 | 13 | 14 | 15 |

Output of Area Analysis stage is a change map - raster where each pixel is assigned an integer value indicating its transition.

### <a id="Modeling"></a>Modeling

A user has a number of factors, init state raster and final state raster. The goal of modeling stage is to create a model that can predict land use changes between those states. Before discussing prediction methods we need to explain common preparation stage.

The first subsection of this section discuses types of input and output data and necessary manipulations with the data, the next subsections describe concrete realizations of predicting models.

#### <a id="Data_types_and_initialization_procedures"></a>Data types and initialization procedures

The next assumptions are currently used by the plugin:

- Initial and final state rasters are categorical one-band rasters, therefore a change map is categorical one-band raster too.
- For ANN, MCE and LR model factor rasters assumed ordinal or continuous (one-band or multiband), but not categorical.

#### <a id="Multilayer_perceptron"></a>Multilayer perceptron

The plugin uses classic realization of Multilayer perceptron. The input data is a collection of pixels of initial state raster and factor rasters. The target output data is the change map.

So, the perceptron model performs the next actions:

1. Initial preprocessing of the data (dummy coding and normalization).
2. Sampling.
3. Training.

The initial stages are described (in general) in the previous section, this subsection discussed the structure of the neural net, the training procedure and particular features of initialization.

MOLUSCE uses multilayer percepron with [numpy.tanh](http://docs.scipy.org/doc/numpy-dev/reference/generated/numpy.tanh.html) sigmoid function. Therefore target variables (the change map categories) should be scaled to (-1, 1) interval during dummy coding instead (0, 1). A user can set arbitrary number of hidden layers (one or more) and arbitrary number (one or more) of neurons in the layers.

The created net has

- <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle (C-1)(2N+1)^{2}+B(2N+1)^{2}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mo stretchy="false">(</mo><mi>C</mi><mo>−</mo><mn>1</mn><mo stretchy="false">)</mo><mo stretchy="false">(</mo><mn>2</mn><mi>N</mi><mo>+</mo><mn>1</mn><msup><mo stretchy="false">)</mo><mrow class="MJX-TeXAtom-ORD"><mn>2</mn></mrow></msup><mo>+</mo><mi>B</mi><mo stretchy="false">(</mo><mn>2</mn><mi>N</mi><mo>+</mo><mn>1</mn><msup><mo stretchy="false">)</mo><mrow class="MJX-TeXAtom-ORD"><mn>2</mn></mrow></msup></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle (C-1)(2N+1)^{2}+B(2N+1)^{2}}</annotation></semantics></math></span><img src="/images/wiki/_math/1b3c79f7252633708cd8567b0347a0793b9e8a1f.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.838ex; width:32.368ex; height:3.176ex;" alt="{\displaystyle (C-1)(2N+1)^{2}+B(2N+1)^{2}}"></span> input neurons;
- <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle M}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mi>M</mi></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle M}</annotation></semantics></math></span><img src="/images/wiki/_math/f82cade9898ced02fdd08712e5f0c0151758a0dd.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.338ex; width:2.442ex; height:2.176ex;" alt="{\displaystyle M}"></span> output neurons (it depends on samplig mode);

Where *C* is the count of land use categories, *N* is the neighborhood size specified by the user, *B* is the summary band count of factor rasters (for example if two factors are one-band and three-band, then *B=4*). *M* usually is a count of uniques categories in the change map (<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle C^{2}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msup><mi>C</mi><mrow class="MJX-TeXAtom-ORD"><mn>2</mn></mrow></msup></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle C^{2}}</annotation></semantics></math></span><img src="/images/wiki/_math/4fd6a5946b7e916352b0afc557f992328bac85e8.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.338ex; width:2.852ex; height:2.676ex;" alt="{\displaystyle C^{2}}"></span>). But the count of output neurons can be less then *M*, it depends on the sampling mode. If mode "Random" is used, some small classes could be omitted during sampling procedure.

The module uses classic backpropagation algorithm with momentum for the learning procedure. Weights correction are performed as

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle w(n+1)=r*dw(n)+m*dw(n-1)}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mi>w</mi><mo stretchy="false">(</mo><mi>n</mi><mo>+</mo><mn>1</mn><mo stretchy="false">)</mo><mo>=</mo><mi>r</mi><mo>∗</mo><mi>d</mi><mi>w</mi><mo stretchy="false">(</mo><mi>n</mi><mo stretchy="false">)</mo><mo>+</mo><mi>m</mi><mo>∗</mo><mi>d</mi><mi>w</mi><mo stretchy="false">(</mo><mi>n</mi><mo>−</mo><mn>1</mn><mo stretchy="false">)</mo></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle w(n+1)=r&#42;dw(n)+m&#42;dw(n-1)}</annotation></semantics></math></span><img src="/images/wiki/_math/bf79ecefbf6e7def1ccf74d49e0358411452d093.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.838ex; width:38.459ex; height:2.843ex;" alt="{\displaystyle w(n+1)=r*dw(n)+m*dw(n-1)}"></span>

where *w* is a vector of neuron weights, *dw* is a vector of weights changes, *n* is an iteration number, *r* is learning rate, *m* is momentum.

Training set is divided in two parts: learning set (80% of samples by default) and validation set (20% of samples).

The module uses on-line learning with stochastic: a random sample is selected from the learning set, the weights of the net are updated during forward/backward propagation.

A error of fitting (for a sample) is the average square error of partial outputs of the net:

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle E={\frac {t_{i}-o_{i}}{d}}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mi>E</mi><mo>=</mo><mrow class="MJX-TeXAtom-ORD"><mfrac><mrow><msub><mi>t</mi><mrow class="MJX-TeXAtom-ORD"><mi>i</mi></mrow></msub><mo>−</mo><msub><mi>o</mi><mrow class="MJX-TeXAtom-ORD"><mi>i</mi></mrow></msub></mrow><mi>d</mi></mfrac></mrow></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle E={&#92;frac {t&#95;{i}-o&#95;{i}}{d}}}</annotation></semantics></math></span><img src="/images/wiki/_math/3a4cd52363a5a81bab03263bc2c6d9a50d35b640.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -2.005ex; width:12.117ex; height:5.343ex;" alt="{\displaystyle E={\frac {t_{i}-o_{i}}{d}}}"></span>

where *E* is a sample error, <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle t_{i}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msub><mi>t</mi><mrow class="MJX-TeXAtom-ORD"><mi>i</mi></mrow></msub></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle t&#95;{i}}</annotation></semantics></math></span><img src="/images/wiki/_math/8b61e3d4d909be4a19c9a554a301684232f59e5a.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.671ex; width:1.639ex; height:2.343ex;" alt="{\displaystyle t_{i}}"></span> is the target value of a output neuron for given sample, <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle o_{i}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msub><mi>o</mi><mrow class="MJX-TeXAtom-ORD"><mi>i</mi></mrow></msub></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle o&#95;{i}}</annotation></semantics></math></span><img src="/images/wiki/_math/c81b6f1251a0d2e12011a746b586c5fa9a132d48.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.671ex; width:1.927ex; height:2.009ex;" alt="{\displaystyle o_{i}}"></span> is the real output value of the neuron, *d* is the count of output neurons.

The module returns the next information about learning:

- Graph of the average square errors. The errors (mean of all *E* on learning set and validation set) are calculated on learning and validation sets after every epoch and plotted on the graph.
- Min validation overall error. This is average square error *E* that is achieved on all validation set (mean of all *E* on validation set). This is the best currently achieved result. The weights of the net are stored and after training the best weights will be returned as the best net.
- Delta overall accuracy. It is the difference between min validation error and current validation error.
- Current validation kappa. It is the kappa statistic achieved on the validation set.

#### <a id="Logistic_regression"></a>Logistic regression

Logistic regression model behavior is very similar to the ANN. The input data is a collection of pixels of initial state raster and factor rasters. The target output data is the change map.

So, the logistic regression model also performs the next actions:

1. Initial preprocessing of the data (dummy coding and normalization).
2. Sampling.
3. Training.

The created model has <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle M((C-1)(2N+1)^{2}+B(2N+1)^{2}+1)}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mi>M</mi><mo stretchy="false">(</mo><mo stretchy="false">(</mo><mi>C</mi><mo>−</mo><mn>1</mn><mo stretchy="false">)</mo><mo stretchy="false">(</mo><mn>2</mn><mi>N</mi><mo>+</mo><mn>1</mn><msup><mo stretchy="false">)</mo><mrow class="MJX-TeXAtom-ORD"><mn>2</mn></mrow></msup><mo>+</mo><mi>B</mi><mo stretchy="false">(</mo><mn>2</mn><mi>N</mi><mo>+</mo><mn>1</mn><msup><mo stretchy="false">)</mo><mrow class="MJX-TeXAtom-ORD"><mn>2</mn></mrow></msup><mo>+</mo><mn>1</mn><mo stretchy="false">)</mo></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle M((C-1)(2N+1)^{2}+B(2N+1)^{2}+1)}</annotation></semantics></math></span><img src="/images/wiki/_math/0ed08f400a75c96c7d3176a5ea67765ece3770d4.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.838ex; width:40.622ex; height:3.176ex;" alt="{\displaystyle M((C-1)(2N+1)^{2}+B(2N+1)^{2}+1)}"></span> coefficients, but only <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle (M-1)((C-1)(2N+1)^{2}+B(2N+1)^{2})}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mo stretchy="false">(</mo><mi>M</mi><mo>−</mo><mn>1</mn><mo stretchy="false">)</mo><mo stretchy="false">(</mo><mo stretchy="false">(</mo><mi>C</mi><mo>−</mo><mn>1</mn><mo stretchy="false">)</mo><mo stretchy="false">(</mo><mn>2</mn><mi>N</mi><mo>+</mo><mn>1</mn><msup><mo stretchy="false">)</mo><mrow class="MJX-TeXAtom-ORD"><mn>2</mn></mrow></msup><mo>+</mo><mi>B</mi><mo stretchy="false">(</mo><mn>2</mn><mi>N</mi><mo>+</mo><mn>1</mn><msup><mo stretchy="false">)</mo><mrow class="MJX-TeXAtom-ORD"><mn>2</mn></mrow></msup><mo stretchy="false">)</mo></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle (M-1)((C-1)(2N+1)^{2}+B(2N+1)^{2})}</annotation></semantics></math></span><img src="/images/wiki/_math/99e40b379566dd27ef92d628abb560a8935f64d6.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.838ex; width:42.431ex; height:3.176ex;" alt="{\displaystyle (M-1)((C-1)(2N+1)^{2}+B(2N+1)^{2})}"></span> are independent. As before (see perceptron discussion), *C* is the count of land use categories, *N* is neighborhood size specified by the user, *B* is summary band count of factor rasters (for example if two factors are user one-band and three-band, then *B=4*). *M* usually is count of uniques categories in the change map (<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle C^{2}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msup><mi>C</mi><mrow class="MJX-TeXAtom-ORD"><mn>2</mn></mrow></msup></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle C^{2}}</annotation></semantics></math></span><img src="/images/wiki/_math/4fd6a5946b7e916352b0afc557f992328bac85e8.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.338ex; width:2.852ex; height:2.676ex;" alt="{\displaystyle C^{2}}"></span>). *M* depends on the sampling mode also.

For example, discuss coefficients of one transition class (transition from land use category 2 to land use category 3, for example). If we have four land use categories 1,2,3,4 and we select one one-band factor and we use 0-neighborhood, we have 5 coefficients per transition class:

- <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle b_{0}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msub><mi>b</mi><mrow class="MJX-TeXAtom-ORD"><mn>0</mn></mrow></msub></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle b&#95;{0}}</annotation></semantics></math></span><img src="/images/wiki/_math/9e425056f502ca07b103ffbf6ac4720e0f8a01f0.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.671ex; width:2.052ex; height:2.509ex;" alt="{\displaystyle b_{0}}"></span> is an intercept;
- <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle b_{1},b_{2},b_{3}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msub><mi>b</mi><mrow class="MJX-TeXAtom-ORD"><mn>1</mn></mrow></msub><mo>,</mo><msub><mi>b</mi><mrow class="MJX-TeXAtom-ORD"><mn>2</mn></mrow></msub><mo>,</mo><msub><mi>b</mi><mrow class="MJX-TeXAtom-ORD"><mn>3</mn></mrow></msub></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle b&#95;{1},b&#95;{2},b&#95;{3}}</annotation></semantics></math></span><img src="/images/wiki/_math/9625a52a67f3ad890d9af1ddd1a8ad6f395d3255.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.671ex; width:8.223ex; height:2.509ex;" alt="{\displaystyle b_{1},b_{2},b_{3}}"></span> are the coefficients of dummy variables of current landuse state (categories of the raster are coded as: 1 = (0, 0, 1); 2 = (0, 1, 0); 3 = (1, 0, 0); 4 = (0, 0, 0), see `Sampler` discussion);
- <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle b_{4}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msub><mi>b</mi><mrow class="MJX-TeXAtom-ORD"><mn>4</mn></mrow></msub></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle b&#95;{4}}</annotation></semantics></math></span><img src="/images/wiki/_math/57a682f95c6535c68d2af9ca31ad196602164982.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.671ex; width:2.052ex; height:2.509ex;" alt="{\displaystyle b_{4}}"></span> is the coefficient of factor pixel (0-neighborhood).

If we select two one-band factors, we have 6 coefficients per transition class:

- <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle b_{0}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msub><mi>b</mi><mrow class="MJX-TeXAtom-ORD"><mn>0</mn></mrow></msub></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle b&#95;{0}}</annotation></semantics></math></span><img src="/images/wiki/_math/9e425056f502ca07b103ffbf6ac4720e0f8a01f0.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.671ex; width:2.052ex; height:2.509ex;" alt="{\displaystyle b_{0}}"></span> is an intercept;
- <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle b_{1},b_{2},b_{3}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msub><mi>b</mi><mrow class="MJX-TeXAtom-ORD"><mn>1</mn></mrow></msub><mo>,</mo><msub><mi>b</mi><mrow class="MJX-TeXAtom-ORD"><mn>2</mn></mrow></msub><mo>,</mo><msub><mi>b</mi><mrow class="MJX-TeXAtom-ORD"><mn>3</mn></mrow></msub></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle b&#95;{1},b&#95;{2},b&#95;{3}}</annotation></semantics></math></span><img src="/images/wiki/_math/9625a52a67f3ad890d9af1ddd1a8ad6f395d3255.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.671ex; width:8.223ex; height:2.509ex;" alt="{\displaystyle b_{1},b_{2},b_{3}}"></span> are the coefficients of dummy variables of current landuse state;
- <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle b_{4}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msub><mi>b</mi><mrow class="MJX-TeXAtom-ORD"><mn>4</mn></mrow></msub></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle b&#95;{4}}</annotation></semantics></math></span><img src="/images/wiki/_math/57a682f95c6535c68d2af9ca31ad196602164982.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.671ex; width:2.052ex; height:2.509ex;" alt="{\displaystyle b_{4}}"></span> is the coefficient of the first factor (0-neighborhood).
- <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle b_{5}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msub><mi>b</mi><mrow class="MJX-TeXAtom-ORD"><mn>5</mn></mrow></msub></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle b&#95;{5}}</annotation></semantics></math></span><img src="/images/wiki/_math/24e5be5f808595c915096b71bd0f6a5524f9999b.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.671ex; width:2.052ex; height:2.509ex;" alt="{\displaystyle b_{5}}"></span> is the coefficient of the second factor (0-neighborhood).

if we use 1-neighborhood and two one-band factors, we have 37 coefficients per transition class:

- <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle b_{0}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msub><mi>b</mi><mrow class="MJX-TeXAtom-ORD"><mn>0</mn></mrow></msub></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle b&#95;{0}}</annotation></semantics></math></span><img src="/images/wiki/_math/9e425056f502ca07b103ffbf6ac4720e0f8a01f0.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.671ex; width:2.052ex; height:2.509ex;" alt="{\displaystyle b_{0}}"></span> is an intercept;
- coefficients from <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle b_{1}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msub><mi>b</mi><mrow class="MJX-TeXAtom-ORD"><mn>1</mn></mrow></msub></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle b&#95;{1}}</annotation></semantics></math></span><img src="/images/wiki/_math/9af2720c91be489f57ecde4bb651b95e113d0144.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.671ex; width:2.052ex; height:2.509ex;" alt="{\displaystyle b_{1}}"></span> thru <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle b_{27}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msub><mi>b</mi><mrow class="MJX-TeXAtom-ORD"><mn>27</mn></mrow></msub></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle b&#95;{27}}</annotation></semantics></math></span><img src="/images/wiki/_math/170b107ec7c8aa06bb5e7c49ab1eb403992af804.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.671ex; width:2.874ex; height:2.509ex;" alt="{\displaystyle b_{27}}"></span> are the coefficients of dummy variables of current landuse state: (<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle b_{1}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msub><mi>b</mi><mrow class="MJX-TeXAtom-ORD"><mn>1</mn></mrow></msub></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle b&#95;{1}}</annotation></semantics></math></span><img src="/images/wiki/_math/9af2720c91be489f57ecde4bb651b95e113d0144.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.671ex; width:2.052ex; height:2.509ex;" alt="{\displaystyle b_{1}}"></span>, ..., <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle b_{3}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msub><mi>b</mi><mrow class="MJX-TeXAtom-ORD"><mn>3</mn></mrow></msub></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle b&#95;{3}}</annotation></semantics></math></span><img src="/images/wiki/_math/dd1031a09c81052cc099119c78507c89e6ff9b27.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.671ex; width:2.052ex; height:2.509ex;" alt="{\displaystyle b_{3}}"></span> are dummy variables for the upper-left corner of 3x3 neighborhood window);
- coefficients from <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle b_{28}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msub><mi>b</mi><mrow class="MJX-TeXAtom-ORD"><mn>28</mn></mrow></msub></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle b&#95;{28}}</annotation></semantics></math></span><img src="/images/wiki/_math/c0634eec5e9a1a1aa7361b2e44ca85b45a322493.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.671ex; width:2.874ex; height:2.509ex;" alt="{\displaystyle b_{28}}"></span> thru <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle b_{36}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msub><mi>b</mi><mrow class="MJX-TeXAtom-ORD"><mn>36</mn></mrow></msub></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle b&#95;{36}}</annotation></semantics></math></span><img src="/images/wiki/_math/0cde7fa17e83d31603f9a8aa75825a955f821f73.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.671ex; width:2.874ex; height:2.509ex;" alt="{\displaystyle b_{36}}"></span> are the coefficients of the first raster pixels (1-neighborhood uses 9 pixels or 3x3 window);
- coefficients from <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle b_{37}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msub><mi>b</mi><mrow class="MJX-TeXAtom-ORD"><mn>37</mn></mrow></msub></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle b&#95;{37}}</annotation></semantics></math></span><img src="/images/wiki/_math/427deff34489eccd2af52d3dad5e6e6c9df041b8.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.671ex; width:2.874ex; height:2.509ex;" alt="{\displaystyle b_{37}}"></span> thru <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle b_{45}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msub><mi>b</mi><mrow class="MJX-TeXAtom-ORD"><mn>45</mn></mrow></msub></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle b&#95;{45}}</annotation></semantics></math></span><img src="/images/wiki/_math/caf225a6e411f0c368e6bfd5293bde0220e57b72.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.671ex; width:2.874ex; height:2.509ex;" alt="{\displaystyle b_{45}}"></span> are the coefficients of the second raster pixels.

#### <a id="Weight_of_evidence"></a>Weight of evidence

Weight of evidence method was developed to process binary maps, but the method was later modified in order to enable it to handle multiple categories of variables. If user uses rasters with continious values, he has to transform them into categorical variables. MOLUSCE implementation uses the last one modification. To handle continiou factors user must split raster values into several categories (range binning). The GUI has a form that allows to perform transformation into categorical variables. A compromise is needed here: if the user set up too many binning values, then a small amount of pixels might fall into a category and accuracy of statistical calculations will be poor; on contrary if the user set up few bins, which will lead to few of weights are formed, that leads to poor accuracy again.

In the binning form GUI doesn't display all of the used rasters: if a raster is already categorical, it doesn't need transformation and it doesn't appear in the form. Currently a simple procedure is used to decide if rasters as categorical: if a raster has more then *MAX_CAT (=100)* unique values, then the raster is supposed to be continious, otherwise the raster is treated as categorical.

The WoE fitting procedure starts after the transformation continious -\> categorical.The change map is divided into series of binary maps (one map per a transition class), then the set of weights are estimated for every binary map.

#### <a id="Multi_criteria_evaluation"></a>Multi criteria evaluation

The goal of the method is to predict a transition class encoded in the change map. Factor rasters are input data, places where a transition occurs are target values. MCE takes pairwaise comparison matrix of factors and calculates weights of every factor. This means, that a user must specify the comparison matrix for every transition class. But count of transition classes increases as <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle O(n^{2})}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mi>O</mi><mo stretchy="false">(</mo><msup><mi>n</mi><mrow class="MJX-TeXAtom-ORD"><mn>2</mn></mrow></msup><mo stretchy="false">)</mo></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle O(n^{2})}</annotation></semantics></math></span><img src="/images/wiki/_math/6cd9594a16cb898b8f2a2dff9227a385ec183392.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.838ex; width:6.032ex; height:3.176ex;" alt="{\displaystyle O(n^{2})}"></span>, where *n* is count of landuse categories (for example if *n=4*, we have 16 transition classes). To specify all comparison matrices for all transitions is too long and boring, that's why the MCE model predicts one transition class only.

The method needs normalization of factor rasters: this implementation uses a linear combination of factors, therefore they should be transformed to <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle [0,1]}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mo stretchy="false">&#91;</mo><mn>0</mn><mo>,</mo><mn>1</mn><mo stretchy="false">&#93;</mo></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle &#91;0,1&#93;}</annotation></semantics></math></span><img src="/images/wiki/_math/738f7d23bb2d9642bab520020873cccbef49768d.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.838ex; width:4.653ex; height:2.843ex;" alt="{\displaystyle [0,1]}"></span>. The module uses the next transformation:

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle X={\frac {x-x_{min}}{x_{max}-x_{min}}}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mi>X</mi><mo>=</mo><mrow class="MJX-TeXAtom-ORD"><mfrac><mrow><mi>x</mi><mo>−</mo><msub><mi>x</mi><mrow class="MJX-TeXAtom-ORD"><mi>m</mi><mi>i</mi><mi>n</mi></mrow></msub></mrow><mrow><msub><mi>x</mi><mrow class="MJX-TeXAtom-ORD"><mi>m</mi><mi>a</mi><mi>x</mi></mrow></msub><mo>−</mo><msub><mi>x</mi><mrow class="MJX-TeXAtom-ORD"><mi>m</mi><mi>i</mi><mi>n</mi></mrow></msub></mrow></mfrac></mrow></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle X={&#92;frac {x-x&#95;{min}}{x&#95;{max}-x&#95;{min}}}}</annotation></semantics></math></span><img src="/images/wiki/_math/0e27e31c868c6f6ddadd6a281ded14b095261df2.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -2.171ex; width:18.128ex; height:5.343ex;" alt="{\displaystyle X={\frac {x-x_{min}}{x_{max}-x_{min}}}}"></span>

where *X* is normalized raster value, *x* is initial raster value, <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle x_{min}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msub><mi>x</mi><mrow class="MJX-TeXAtom-ORD"><mi>m</mi><mi>i</mi><mi>n</mi></mrow></msub></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle x&#95;{min}}</annotation></semantics></math></span><img src="/images/wiki/_math/ef31f43936352af23bab53f8e5102ebc14c4f5c7.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.671ex; width:4.558ex; height:2.009ex;" alt="{\displaystyle x_{min}}"></span> is the min value of the raster, <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle x_{max}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msub><mi>x</mi><mrow class="MJX-TeXAtom-ORD"><mi>m</mi><mi>a</mi><mi>x</mi></mrow></msub></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle x&#95;{max}}</annotation></semantics></math></span><img src="/images/wiki/_math/7a8c916a64423d71f2a554322317172b019adf6d.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.671ex; width:4.815ex; height:2.009ex;" alt="{\displaystyle x_{max}}"></span> is the max value of the raster.

### <a id="Simulation"></a>Simulation

`Simulator` module performs land use change evaluation procedure. It takes as input the next data:

- Initial state raster;
- Factor rasters;
- Model.

Initial state raster contains information about current land use categories, factor rasters contain information about explanatory variables. Model is a predictor that calculates transition potentials in the condition of the factors and current land use. So module doesn't uses implicit transition rules, it uses transition potentials generated by the models. The neighborhood effect is achieved if a model uses neighborhood during training, for example logistic regression has a coefficient for every neighbor and the coefficient affects the transition potential. If model doesn't uses neighborhood, `Simulator` takes into account only general patterns.

The module works as follow scheme:

1. `Simulator` takes transition probabilities from the transition matrix and calculates count of pixels that has to be changed (for every transition class);
2. `Simulator` calls a model, pass to it initial state raster and factor rasters;
3. The model scans pixels of the rasters (and its neighbors if the model uses neigborhood) and calculates transition potentials of every transition class;
4. `Simulator` constructs a 'certancy' raster: the pixel of the raster are the difference between two most large potentials of correspondent pixels of transition potential rasters. As result the raster contains the model confidence: the bigger is difference, the bigger is confidence;
5. `Simulator` constructs a raster of the most probable transitions: the pixels of the raster are the transition class with the biggest potential of transition. This raster is an auxiliary raster used during the next stage;
6. For every transition class `Simulator` searches in the raster of the most probable transitions a needed count of pixels with the greatest confidence and changes the category of the pixels. If confidence of two or more pixels are close, then random choise of the pixel is used.

The module gives the next outputs:

- Rasters of transition potential (scaled to percents) that are output from the models;
- Raster of the difference between the two most large potentials or 'certancy';
- Result of simulation.

The described scheme is used if a user specified only one iteration of simulation. If several iterations have to be preformed, in general the scheme is the same, but initial state rasters are changed on the next iterations: the first simulated map is the initial state map for the second iteration, the result of the second iteration is the initial states of the third iteration and so on.

### <a id="Validation"></a>Validation

Validation module allows to check accuracy of the simulation. MOLUSCE has three types of validation:

- Kappa statistics;
- Error budget validation;
- Error map validation.

#### <a id="Kappa"></a>Kappa

The module calculates three types of kappa statistic:

1. Kappa:
   <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle K={\frac {P(A)-P(E)}{1-P(E)}}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mi>K</mi><mo>=</mo><mrow class="MJX-TeXAtom-ORD"><mfrac><mrow><mi>P</mi><mo stretchy="false">(</mo><mi>A</mi><mo stretchy="false">)</mo><mo>−</mo><mi>P</mi><mo stretchy="false">(</mo><mi>E</mi><mo stretchy="false">)</mo></mrow><mrow><mn>1</mn><mo>−</mo><mi>P</mi><mo stretchy="false">(</mo><mi>E</mi><mo stretchy="false">)</mo></mrow></mfrac></mrow></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle K={&#92;frac {P(A)-P(E)}{1-P(E)}}}</annotation></semantics></math></span><img src="/images/wiki/_math/680daa27560051b74f407044e3169df6f79eca22.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -2.671ex; width:19.469ex; height:6.509ex;" alt="{\displaystyle K={\frac {P(A)-P(E)}{1-P(E)}}}"></span>
2. Kappa location:
   <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle K_{loc}={\frac {P(A)-P(E)}{P_{max}-P(E)}}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msub><mi>K</mi><mrow class="MJX-TeXAtom-ORD"><mi>l</mi><mi>o</mi><mi>c</mi></mrow></msub><mo>=</mo><mrow class="MJX-TeXAtom-ORD"><mfrac><mrow><mi>P</mi><mo stretchy="false">(</mo><mi>A</mi><mo stretchy="false">)</mo><mo>−</mo><mi>P</mi><mo stretchy="false">(</mo><mi>E</mi><mo stretchy="false">)</mo></mrow><mrow><msub><mi>P</mi><mrow class="MJX-TeXAtom-ORD"><mi>m</mi><mi>a</mi><mi>x</mi></mrow></msub><mo>−</mo><mi>P</mi><mo stretchy="false">(</mo><mi>E</mi><mo stretchy="false">)</mo></mrow></mfrac></mrow></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle K&#95;{loc}={&#92;frac {P(A)-P(E)}{P&#95;{max}-P(E)}}}</annotation></semantics></math></span><img src="/images/wiki/_math/a47e20f08415ebdb547e5efec35bfc99f4a65799.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -2.671ex; width:21.608ex; height:6.509ex;" alt="{\displaystyle K_{loc}={\frac {P(A)-P(E)}{P_{max}-P(E)}}}"></span>
3. Kappa histogram:
   <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle K_{h}={\frac {P_{max}-P(E)}{1-P(E)}}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msub><mi>K</mi><mrow class="MJX-TeXAtom-ORD"><mi>h</mi></mrow></msub><mo>=</mo><mrow class="MJX-TeXAtom-ORD"><mfrac><mrow><msub><mi>P</mi><mrow class="MJX-TeXAtom-ORD"><mi>m</mi><mi>a</mi><mi>x</mi></mrow></msub><mo>−</mo><mi>P</mi><mo stretchy="false">(</mo><mi>E</mi><mo stretchy="false">)</mo></mrow><mrow><mn>1</mn><mo>−</mo><mi>P</mi><mo stretchy="false">(</mo><mi>E</mi><mo stretchy="false">)</mo></mrow></mfrac></mrow></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle K&#95;{h}={&#92;frac {P&#95;{max}-P(E)}{1-P(E)}}}</annotation></semantics></math></span><img src="/images/wiki/_math/df47f50d36419e81d870caddf06be28f8b510bcb.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -2.671ex; width:20.235ex; height:6.509ex;" alt="{\displaystyle K_{h}={\frac {P_{max}-P(E)}{1-P(E)}}}"></span>

where <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle P(A)=\sum _{i=1}^{c}p_{ii}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mi>P</mi><mo stretchy="false">(</mo><mi>A</mi><mo stretchy="false">)</mo><mo>=</mo><munderover><mo>∑</mo><mrow class="MJX-TeXAtom-ORD"><mi>i</mi><mo>=</mo><mn>1</mn></mrow><mrow class="MJX-TeXAtom-ORD"><mi>c</mi></mrow></munderover><msub><mi>p</mi><mrow class="MJX-TeXAtom-ORD"><mi>i</mi><mi>i</mi></mrow></msub></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle P(A)=&#92;sum &#95;{i=1}^{c}p&#95;{ii}}</annotation></semantics></math></span><img src="/images/wiki/_math/eaf9fd94beb099d13309d4bb9692d0d407d0fbf2.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -3.005ex; width:14.675ex; height:6.843ex;" alt="{\displaystyle P(A)=\sum _{i=1}^{c}p_{ii}}"></span>, <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle P(E)=\sum _{i=1}^{c}p_{iT}p_{Ti}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mi>P</mi><mo stretchy="false">(</mo><mi>E</mi><mo stretchy="false">)</mo><mo>=</mo><munderover><mo>∑</mo><mrow class="MJX-TeXAtom-ORD"><mi>i</mi><mo>=</mo><mn>1</mn></mrow><mrow class="MJX-TeXAtom-ORD"><mi>c</mi></mrow></munderover><msub><mi>p</mi><mrow class="MJX-TeXAtom-ORD"><mi>i</mi><mi>T</mi></mrow></msub><msub><mi>p</mi><mrow class="MJX-TeXAtom-ORD"><mi>T</mi><mi>i</mi></mrow></msub></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle P(E)=&#92;sum &#95;{i=1}^{c}p&#95;{iT}p&#95;{Ti}}</annotation></semantics></math></span><img src="/images/wiki/_math/7a7345de13da44f3fe74a655f19db82750c085b3.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -3.005ex; width:18.423ex; height:6.843ex;" alt="{\displaystyle P(E)=\sum _{i=1}^{c}p_{iT}p_{Ti}}"></span>, <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle P_{max}=\sum _{i=1}^{c}min(p_{iT},p_{Ti})}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msub><mi>P</mi><mrow class="MJX-TeXAtom-ORD"><mi>m</mi><mi>a</mi><mi>x</mi></mrow></msub><mo>=</mo><munderover><mo>∑</mo><mrow class="MJX-TeXAtom-ORD"><mi>i</mi><mo>=</mo><mn>1</mn></mrow><mrow class="MJX-TeXAtom-ORD"><mi>c</mi></mrow></munderover><mi>m</mi><mi>i</mi><mi>n</mi><mo stretchy="false">(</mo><msub><mi>p</mi><mrow class="MJX-TeXAtom-ORD"><mi>i</mi><mi>T</mi></mrow></msub><mo>,</mo><msub><mi>p</mi><mrow class="MJX-TeXAtom-ORD"><mi>T</mi><mi>i</mi></mrow></msub><mo stretchy="false">)</mo></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle P&#95;{max}=&#92;sum &#95;{i=1}^{c}min(p&#95;{iT},p&#95;{Ti})}</annotation></semantics></math></span><img src="/images/wiki/_math/f9e5915f42387a9a9df280005268ba5ff57b7b1b.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -3.005ex; width:25.151ex; height:6.843ex;" alt="{\displaystyle P_{max}=\sum _{i=1}^{c}min(p_{iT},p_{Ti})}"></span> and <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle p_{ij}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msub><mi>p</mi><mrow class="MJX-TeXAtom-ORD"><mi>i</mi><mi>j</mi></mrow></msub></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle p&#95;{ij}}</annotation></semantics></math></span><img src="/images/wiki/_math/ca46e6d560ac4e615adcd6d053cd476f4aadfcbd.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -1.005ex; margin-left: -0.089ex; width:2.736ex; height:2.343ex;" alt="{\displaystyle p_{ij}}"></span> is the *i,j*-th cell of contingency table, <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle p_{iT}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msub><mi>p</mi><mrow class="MJX-TeXAtom-ORD"><mi>i</mi><mi>T</mi></mrow></msub></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle p&#95;{iT}}</annotation></semantics></math></span><img src="/images/wiki/_math/54afd4fb1448a78bd620bb3a0f998d38f5f597c7.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.671ex; margin-left: -0.089ex; width:3.216ex; height:2.009ex;" alt="{\displaystyle p_{iT}}"></span> is the sum of all cells in *i*-th row, <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle p_{Tj}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msub><mi>p</mi><mrow class="MJX-TeXAtom-ORD"><mi>T</mi><mi>j</mi></mrow></msub></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle p&#95;{Tj}}</annotation></semantics></math></span><img src="/images/wiki/_math/af161300b175b686cc4eb8a690c122a4fcfd3d35.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -1.005ex; margin-left: -0.089ex; width:3.326ex; height:2.343ex;" alt="{\displaystyle p_{Tj}}"></span> is the sum of all cells in *j*-th column, *c* is count of raster categories.

#### <a id="Error_budget"></a>Error budget

MOLUSCE uses [Error Budget](http://www.econgeography.org/~rpontius/pontius_suedmeyer_2004_rsgisaa.pdf) technique for validation. The article propose 15 types of statistic, but MOLUSCE calculates and plots 5 of the most important of them:

- No location information, no quantity information;
- No location information, medium quantity information;
- Medium location information, medium quantity information;
- Perfect location information, medium quantity information;
- Perfect location information, perfect quantity information.

The used scale denominator is two, that means that every iteration the module increases the pixels area of reference and comparison rasters in four times.

#### <a id="Error_map"></a>Error map

MOLUSCE produces map of errors. This map contains information about false predictions in simulated raster. The error map can be constructed by compassion of simulated map and reference map. The errors of simulation are stored in the error map.

Error map creating procedure has two modifications: two map comparison case and three map comparison case.

##### <a id="Two_maps_comparison_case"></a>Two maps comparison case

This modification compares simulated map and reference map.

Traditional approach to two class (C1 and C2) problem uses tree types of prediction statuses:

|  | Reference Map C1 | Reference Map C1 |
| --- | --- | --- |
| Simulated C1 | Hit | Misses |
| Simulated C2 | False alarms | Hit |

In common case (N classes) count of the possible types of errors is rather large, for example if three land use classes are analyzed, then there are 9 possible transition classes and there are three hits in the table:

|  | Reference Map C1 | Reference Map C1 | Reference Map C3 |
| --- | --- | --- | --- |
| Simulated C1 | Hit | Error (type 12) | Error (type 13) |
| Simulated C2 | Error (type 21) | Hit | Error (type 23) |
| Simulated C3 | Error (type 31) | Error (type 32) | Hit |

So in case of N class problem the classification "hits, misses, false alarm" is not so good because the terms "Misses" and "False Alarms" became ambiguous.

MOLUSCE uses common N class approach, when error map contains every transition type error marked by a particular color, "Hits" are transparent. The errors are coded as transitions in change maps (see Area Analysis section).

An example of error map for land use classes "Forest", "Agriculture", "Urban" and "Pasture" is presented on the picture below.

[<img alt="Example of error map" src="/images/wiki/molusce-tech-en/ValidationMap.png" decoding="async" width="700" height="281">](/images/wiki/molusce-tech-en/ValidationMap.png "Example of error map")

This picture contains location of error pixels. If a transition for a certain location was simulated correctly then the pixel is transparent (white color on the picture). If the transition was simulated incorrect, then the pixel is colored. For example a big cloud of light-green pixels is located on the right side of the error map, the color says that the pixels mark locations of false "Urban to Pasture" transition. This means that in the reference map the pixel has "Urban" meaning but in the simulated map the pixel is "Pasture". A similar interpretation can be done for other colors.

#### <a id="Three_map_comparison_case"></a>Three map comparison case

This modification uses three rasters for checking: simulated map, reference map and initial map.

The same idea of comparison is used for checking persistent classes and simulation errors. Persistent classes are pixels that are constant in initial raster, reference raster and simulated raster. Such pixels are marked by a certain color, "Hits" are transparent and transition errors are marked as in the two-map comparison problem.

## <a id="Special_topics"></a>Special topics

### <a id="Memory_Usage"></a>Memory Usage

This section contains some examples of the plugin memory usage. The table lists stage of analysis and approximate memory usage (reported by system resource manager). Column Memory shows information about peak memory usage achieved during the stage; later stages can accumulate memory usage from previous stages (for example simulation stage needs data of model stage), but after completing a stage some of unused memory can be released. This process can be viewed in the tables.

The table contains data about tree landuse class task and three one-band factors, the raster sizes are approximately 2000x2500 pixels. In the table ANN has one hidden layer of 10 neurons. The models are trained on 2500 samples, neighborhood is 1.

| Stage | Peak memory usage (Mb) |
| --- | --- |
| Reading rasters | 45 |
| Correlation checking | 375 |
| Updating transition statistic | 355 |
| Creating change map | 385 |
| ANN training | 500 |
| LR training | 450 |
| WoE training (2 range breaks) | 1100 |
| Simulation | 1200 |
| Error budget validation | 1000 |
| Kappa validation | 750 |
| Creating error map | 700 |
