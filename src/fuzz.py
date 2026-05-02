import numpy as np
import UPAFuzzySystems as UPAfs

# ___________________________________________________________________________________
class fuzz():

    def __init__(self):
        
        #Input Universe
        depth_var_set = UPAfs.fuzzy_universe('Depth_Variance', np.arange(0,1,1e-3), 'continuous')
        depth_var_set.add_fuzzyset('Inappropriate','trapmf',[0,0,0.3,0.7])
        depth_var_set.add_fuzzyset('Appropriate','trapmf',[0.3,0.7,1,1])

        # depth_var_set.view_fuzzy()


        flatness_set = UPAfs.fuzzy_universe('flatness', np.arange(0,1,1e-3), 'continuous')
        flatness_set.add_fuzzyset('Inappropriate','trapmf',[0,0,0.3,0.7])
        flatness_set.add_fuzzyset('Appropriate','trapmf',[0.3,0.7,1,1])


        steepness_set = UPAfs.fuzzy_universe('steepness', np.arange(0,1,1e-3), 'continuous')
        steepness_set.add_fuzzyset('Inappropriate','trapmf',[0,0,0.3,0.7])
        steepness_set.add_fuzzyset('Appropriate','trapmf',[0.3,0.7,1,1])


        inclination_set = UPAfs.fuzzy_universe('inclination', np.arange(0,1,1e-3), 'continuous')
        inclination_set.add_fuzzyset('Inappropriate','trapmf',[0,0,0.3,0.7])
        inclination_set.add_fuzzyset('Appropriate','trapmf',[0.3,0.7,1,1])




        #output space
        landing_set = UPAfs.fuzzy_universe('landing_score', np.arange(0,1,1e-3), 'continuous')

        landing_set.add_fuzzyset('0','trapmf',[0,0,0.1,0.2])
        landing_set.add_fuzzyset('1','trimf',[0.1,0.2,0.3])
        landing_set.add_fuzzyset('2','trimf',[0.2,0.3,0.4])
        landing_set.add_fuzzyset('3','trimf',[0.3,0.4,0.5])
        landing_set.add_fuzzyset('4','trimf',[0.4,0.5,0.6])
        landing_set.add_fuzzyset('5','trimf',[0.5,0.6,0.7])
        landing_set.add_fuzzyset('6','trimf',[0.6,0.7,0.8])
        landing_set.add_fuzzyset('7','trapmf',[0.7,0.8,1,1])

        # landing_set.view_fuzzy()


        # Rules
        #Defining Rules and Building Inference System
        Mamdani1 = UPAfs.inference_system('Mamdani')
        Mamdani1.add_premise(depth_var_set)
        Mamdani1.add_premise(flatness_set)
        Mamdani1.add_premise(steepness_set)
        Mamdani1.add_premise(inclination_set)

        Mamdani1.add_consequence(landing_set)
        Mamdani1.add_rule(premises_r = [
                                        ['Depth_Variance','Inappropriate'], 
                                        ['flatness' , 'Inappropriate'    ], 
                                        ['steepness', 'Inappropriate'    ],
                                        ['inclination', 'Inappropriate'  ]
                                        ], 
                                        conectors_r=['and','and','and'],
                                        consequences_r= [['landing_score','0']])

        Mamdani1.add_rule(premises_r = [
                                        ['Depth_Variance','Appropriate'], 
                                        ['flatness' , 'Inappropriate'    ], 
                                        ['steepness', 'Inappropriate'    ],
                                        ['inclination', 'Inappropriate'  ]
                                        ], 
                                        conectors_r=['and','and','and'],
                                        consequences_r= [['landing_score','1']])


        Mamdani1.add_rule(premises_r = [
                                        ['Depth_Variance','Inappropriate'], 
                                        ['flatness' , 'Appropriate'    ], 
                                        ['steepness', 'Inappropriate'    ],
                                        ['inclination', 'Inappropriate'  ]
                                        ], 
                                        conectors_r=['and','and','and'],
                                        consequences_r= [['landing_score','3']])


        Mamdani1.add_rule(premises_r = [
                                        ['Depth_Variance','Inappropriate'], 
                                        ['flatness' , 'Inappropriate'    ], 
                                        ['steepness', 'Appropriate'    ],
                                        ['inclination', 'Inappropriate'  ]
                                        ], 
                                        conectors_r=['and','and','and'],
                                        consequences_r= [['landing_score','1']])


        Mamdani1.add_rule(premises_r = [
                                        ['Depth_Variance','Inappropriate'], 
                                        ['flatness' , 'Inappropriate'    ], 
                                        ['steepness', 'Inappropriate'    ],
                                        ['inclination', 'Appropriate'  ]
                                        ], 
                                        conectors_r=['and','and','and'],
                                        consequences_r= [['landing_score','1']])


        Mamdani1.add_rule(premises_r = [
                                        ['Depth_Variance','Appropriate'], 
                                        ['flatness' , 'Appropriate'    ], 
                                        ['steepness', 'Inappropriate'    ],
                                        ['inclination', 'Inappropriate'  ]
                                        ], 
                                        conectors_r=['and','and','and'],
                                        consequences_r= [['landing_score','4']])


        Mamdani1.add_rule(premises_r = [
                                        ['Depth_Variance','Appropriate'], 
                                        ['flatness' , 'Inappropriate'    ], 
                                        ['steepness', 'Appropriate'    ],
                                        ['inclination', 'Inappropriate'  ]
                                        ], 
                                        conectors_r=['and','and','and'],
                                        consequences_r= [['landing_score','4']])



        Mamdani1.add_rule(premises_r = [
                                        ['Depth_Variance','Appropriate'], 
                                        ['flatness' , 'Inappropriate'    ], 
                                        ['steepness', 'Inappropriate'    ],
                                        ['inclination', 'Appropriate'  ]
                                        ], 
                                        conectors_r=['and','and','and'],
                                        consequences_r= [['landing_score','5']])


        Mamdani1.add_rule(premises_r = [
                                        ['Depth_Variance','Inappropriate'], 
                                        ['flatness' , 'Appropriate'    ], 
                                        ['steepness', 'Appropriate'    ],
                                        ['inclination', 'Inappropriate'  ]
                                        ], 
                                        conectors_r=['and','and','and'],
                                        consequences_r= [['landing_score','5']])


        Mamdani1.add_rule(premises_r = [
                                        ['Depth_Variance','Inappropriate'], 
                                        ['flatness' , 'Appropriate'    ], 
                                        ['steepness', 'Inappropriate'    ],
                                        ['inclination', 'Appropriate'  ]
                                        ], 
                                        conectors_r=['and','and','and'],
                                        consequences_r= [['landing_score','5']])

        Mamdani1.add_rule(premises_r = [
                                        ['Depth_Variance','Inappropriate'], 
                                        ['flatness' , 'Appropriate'    ], 
                                        ['steepness', 'Inappropriate'    ],
                                        ['inclination', 'Appropriate'  ]
                                        ], 
                                        conectors_r=['and','and','and'],
                                        consequences_r= [['landing_score','5']])

        Mamdani1.add_rule(premises_r = [
                                        ['Depth_Variance','Inappropriate'], 
                                        ['flatness' , 'Appropriate'    ], 
                                        ['steepness', 'Inappropriate'    ],
                                        ['inclination', 'Appropriate'  ]
                                        ], 
                                        conectors_r=['and','and','and'],
                                        consequences_r= [['landing_score','5']])


        Mamdani1.add_rule(premises_r = [
                                        ['Depth_Variance','Inappropriate'], 
                                        ['flatness' , 'Inappropriate'    ], 
                                        ['steepness', 'Appropriate'    ],
                                        ['inclination', 'Appropriate'  ]
                                        ], 
                                        conectors_r=['and','and','and'],
                                        consequences_r= [['landing_score','5']])


        Mamdani1.add_rule(premises_r = [
                                        ['Depth_Variance','Inappropriate'], 
                                        ['flatness' , 'Appropriate'    ], 
                                        ['steepness', 'Appropriate'    ],
                                        ['inclination', 'Appropriate'  ]
                                        ], 
                                        conectors_r=['and','and','and'],
                                        consequences_r= [['landing_score','6']])


        Mamdani1.add_rule(premises_r = [
                                        ['Depth_Variance','Appropriate'], 
                                        ['flatness' , 'Inappropriate'  ], 
                                        ['steepness', 'Appropriate'    ],
                                        ['inclination', 'Appropriate'  ]
                                        ], 
                                        conectors_r=['and','and','and'],
                                        consequences_r= [['landing_score','6']])



        Mamdani1.add_rule(premises_r = [
                                        ['Depth_Variance','Appropriate'], 
                                        ['flatness' , 'Appropriate'    ], 
                                        ['steepness', 'Inappropriate'  ],
                                        ['inclination', 'Appropriate'  ]
                                        ], 
                                        conectors_r=['and','and','and'],
                                        consequences_r= [['landing_score','6']])


        Mamdani1.add_rule(premises_r = [
                                        ['Depth_Variance','Appropriate'], 
                                        ['flatness' , 'Appropriate'    ], 
                                        ['steepness', 'Appropriate'    ],
                                        ['inclination', 'Inappropriate' ]
                                        ], 
                                        conectors_r=['and','and','and'],
                                        consequences_r= [['landing_score','6']])



        Mamdani1.add_rule(premises_r = [
                                        ['Depth_Variance','Appropriate'], 
                                        ['flatness' , 'Appropriate'    ], 
                                        ['steepness', 'Appropriate'    ],
                                        ['inclination', 'Appropriate' ]
                                        ], 
                                        conectors_r=['and','and','and'],
                                        consequences_r= [['landing_score','7']])

        Mamdani1.configure('Mamdani')
        Mamdani1.build()
