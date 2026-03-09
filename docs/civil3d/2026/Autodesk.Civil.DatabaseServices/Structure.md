The drawing shape used to represent items such as manholes, catch basins, and headwalls used in utility networks. A Structure connects pipes together to form a pipe network.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      RXObject\
        Drawable\
          DBObject\
            Entity\
              Curve\
                Entity\
                  [Autodesk.Civil.DatabaseServicesEntity](Entity.md)\
                    [Autodesk.Civil.DatabaseServicesGeoEntity](GeoEntity.md)\
                      [Autodesk.Civil.DatabaseServicesPart](Part.md)\
                        Autodesk.Civil.DatabaseServicesStructure\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class Structure : Part
```

#### VB

```
Public NotInheritable Class Structure
	Inherits Part
```

#### C++

```
public ref class Structure sealed : public Part
```

The Structure type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Application](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6c8eb140-7eee-7c6f-e283-52289fa12db1.htm) | Gets the Application. Not currently implemented.  (Inherited from [Entity](Entity.md)) |
|  | [AutomaticRimSurfaceAdjustment](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a3394c56-da00-1436-d6bf-af00089fa9b7.htm) | Gets or sets whether the rim should be automatically adjusted. |
|  | [BarrelPipeClearance](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6d417edb-f031-5ace-748a-77497ef7fdc5.htm) | Gets the clearance of barrel pipe. |
|  | [BoundingShape](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4f439309-e326-18a2-ef23-70a3850e6a61.htm) | Gets the structure bounding shape. |
|  | [BypassTarget](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/51ffa150-ada3-6e53-386b-308dbfd944d2.htm) | Gets or sets the bypass target structure for this inlet structure. |
|  | [CatchmentsArea](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2d85d7b2-4639-a501-3581-85133f702f87.htm) | Gets or sets the total areas of flow-in catchments. |
|  | [CatchmentsRunoffCoefficient](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/129091ef-74c9-1544-cf86-920c41580ecb.htm) | Gets or sets the weighted Runoff Coefficient of flow-in catchments. |
|  | [CatchmentsTimeOfConcentration](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/59ad35ca-2231-34cf-b862-1fff8ffc7401.htm) | Gets or sets the longest Time of Concentration of flow-in catchments. |
|  | [ConeHeight](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f06bbc16-a883-e722-e7d1-5919cbb58ea8.htm) | Gets the height of the cone shaped section of the structure. |
|  | [ConnectedPartCount](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4c704f6a-c9a6-e0a0-a322-761ca43e8f9e.htm) | Gets the number of parts that connects to the part  (Inherited from [Part](Part.md)) |
|  | [ConnectedPipe](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fa644a2e-6669-9dc0-6e9f-8b94abc2a902.htm) | Gets the pipe connected to the structure by index. |
|  | [ConnectedPipesCount](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b6abad19-18eb-d366-275b-96b3573a8c6e.htm) | Gets the count of the pipes connected to the structure. |
|  | [ControlSumpBy](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2eb86425-c93d-12f1-4b0f-6e8bd9a2bf74.htm) | Gets or sets how the sump should be adjusted. |
|  | [Cover](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2fed0ea8-19d6-b344-a251-c2e2759cb7b1.htm) | Gets the model or type of grate used for a structure intended to be used as a catchbasin. |
|  | [Description](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/751d9a84-e54f-fe00-8ed3-fcd5e0a052f1.htm) | Gets or sets the Entity object's description.  (Inherited from [Entity](Entity.md)) |
|  | [DiameterOrWidth](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/30e3e972-80ae-cfcc-2add-1f0fef60e3d7.htm) | Gets the structure diameter or width. |
|  | [DisplayName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2629052f-fc61-f600-baa0-f5bc5ba3e4c7.htm) | Gets the Entity object's display name.  (Inherited from [Entity](Entity.md)) |
|  | [Document](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/af463576-0cf6-322d-27b6-7eb56f9e669f.htm) | Gets the Document. Not currently implemented.  (Inherited from [Entity](Entity.md)) |
|  | [Domain](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c7dd0399-8d47-967e-abe9-f03c7f931c68.htm) | Gets the part's domain.  (Inherited from [Part](Part.md)) |
|  | [Easting](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/54d8ba11-5104-c712-bd7a-81eaa00cf178.htm) | Gets or sets the structure’s easting. |
|  | [EnergyGradeLine](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/66586cd9-a320-da96-56ef-24a0b71ed854.htm) | Gets or sets the elevation of the energy grade line for pipe networks that contain this data. |
|  | [FingerPrint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ae0e32a3-5a2e-2e79-5ea4-0fb99e170476.htm) | Gets or sets FingerPrint of the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [FloorThickness](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/07c8177f-fdd7-95e7-64bd-07fc66034cee.htm) | Gets the thickness of the bottom of the structure. |
|  | [FolderId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1b239e15-c3a2-eda5-2a3a-5c9c40d54078.htm) | Gets the folder ObjectId of the Entity Returns ObjectId::Null if the Entity is located in root folder  (Inherited from [Entity](Entity.md)) |
|  | [Frame](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/40f74c43-311d-28cf-62c2-45ee26009894.htm) | Gets the model or type of frame used for a structure. |
|  | [FrameDiameter](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/07ffc683-6683-2f7b-4bab-f618172b93f6.htm) | Gets the diameter of the structure’s frame. |
|  | [FrameHeight](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/aff6acc2-bbd5-2a95-f028-01b1f7f14d8a.htm) | Gets the height of the structure’s frame. |
|  | [Grate](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/84394fca-68fc-afc4-303f-779d6dd82b2a.htm) | Gets the grate of the pipe. |
|  | [HeadwallBaseThickness](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5ce51807-d0cf-f102-01de-219e58906796.htm) | Gets the thickness of the base of the headwall. |
|  | [HeadwallBaseWidth](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c27a8dc8-a6b6-ead2-6018-0b434aefb9e9.htm) | Gets the width of the base of the headwall. |
|  | [Height](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ae4dc8c9-b71b-c9e5-e661-0c47c73f0578.htm) | Gets the structure height. |
|  | [HydraulicGradeLine](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1357b5fe-8433-3344-5b8f-ec552587af24.htm) | Gets or sets the elevation of the hydraulic grade line for pipe networks that contain this data. |
|  | [InletClogging](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b2aa5fea-64a9-66a9-d567-17d50d3fb71f.htm) | Gets or sets the inlet clogging for the structure which is an Inlet. Thrown when the newValue is not within the range of [0, 1]. Thrown when the structure's StructureType is neither a GrateInlet, CurbInlet, nor a CombinationInlet. |
|  | [InletCurbOpeningHeight](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b91a07ed-5120-ecee-aa31-c945bf76da9a.htm) | Gets or sets the inlet curb opening height for the structure which is an curb inlet. Thrown when the structure's StructureType is neither a CurbInlet, nor a CombinationInlet. |
|  | [InletCurbOpeningLength](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/3ea8b6a3-3d27-7641-727e-a1b7fe18e18d.htm) | Gets or sets the inlet curb opening length for the structure which is an curb inlet. Thrown when the structure's StructureType is neither a CurbInlet, nor a CombinationInlet. |
|  | [InletGrateLength](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1588a4e9-f40c-5cc4-fb94-f5516fa2f695.htm) | Gets or sets the inlet grate length for the structure which is an grate inlet. Thrown when the structure's StructureType is neither a GrateInlet, nor a CombinationInlet. |
|  | [InletGrateType](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/85b757da-400b-72fa-b194-31bbb8d03a14.htm) | Gets or sets the inlet grate type for the structure which is either a GrateInlet or a CombinationInlet. Thrown when the structure's StructureType is neither GrateInlet nor CombinationInlet. |
|  | [InletGrateWidth](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b74e6460-20fd-f881-d74d-0eae6a59a7e4.htm) | Gets or sets the inlet grate width for the structure which is an grate inlet. Thrown when the structure's StructureType is neither a GrateInlet, nor a CombinationInlet. |
|  | [InletGutterCrossSlope](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c2f175b7-f103-beb0-cdad-419f1b29b790.htm) | Gets or sets the inlet gutter cross slope for the structure which is an Inlet. Thrown when the structure's StructureType is neither a GrateInlet, CurbInlet, nor a CombinationInlet. |
|  | [InletGutterManningsCoefficient](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9e4bf611-d0cf-52d9-03a3-f557eef4b770.htm) | Gets or sets the inlet gutter Manning's coefficient for the structure which is an Inlet. Thrown when the structure's StructureType is neither a GrateInlet, CurbInlet, nor a CombinationInlet. |
|  | [InletGutterWidth](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/64d80162-76c3-1e49-1bf3-5827e842d821.htm) | Gets or sets the inlet gutter width for the structure which is an Inlet. Thrown when the structure's StructureType is neither a GrateInlet, CurbInlet, nor a CombinationInlet. |
|  | [InletLocalDepression](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4b25ede6-13d2-66ad-51b3-22f6f94cadd0.htm) | Gets or sets the inlet local depression for the structure which is an Inlet. Thrown when the structure's StructureType is neither a GrateInlet, CurbInlet, nor a CombinationInlet. |
|  | [InletLocation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/baa3645c-62fa-542b-dc85-95241ff942cc.htm) | Gets or sets the inlet location for the structure which is an Inlet. Thrown when the structure's StructureType is neither a GrateInlet, CurbInlet, nor a CombinationInlet. |
|  | [InletLongitudinalSlope](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/248e58d1-c238-bf79-abd9-83ff1ec79031.htm) | Gets or sets the inlet longitudinal slope for the structure which is an Inlet. Thrown when the structure's StructureType is neither a GrateInlet, CurbInlet, nor a CombinationInlet. Thrown when the structure location is not On Grade. |
|  | [InletRoadCrossSlope](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f24b3ac7-df5a-2015-27df-2019aea3d459.htm) | Gets or sets the inlet road cross slope for the structure which is an Inlet. Thrown when the structure's StructureType is neither a GrateInlet, CurbInlet, nor a CombinationInlet. |
|  | [InletThroatAngle](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/54703a97-34c7-56bb-9dac-2775001d3692.htm) | Gets or sets the inlet throat angle for the structure which is either a CurbInlet or a CombinationInlet. Thrown when the structure's StructureType is neither CurbInlet nor CombinationInlet. |
|  | [InnerDiameterOrWidth](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1aed6563-15a1-1606-58bb-b9210565deab.htm) | Gets the structure inner diameter or width. |
|  | [InnerLength](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2480fc55-082e-2b40-6ae9-cae96e9f722b.htm) | Gets the structure inner length. |
|  | [IsCWSReferenceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/baa311eb-b969-c6a7-36fb-35b50fec725e.htm) | Gets whether the Entity is a Civil Worksharing reference object. A Civil Worksharing reference object is a Civil object shared to Shared Space. It is not editable. But it can be updated to the new version in the Shared Space.  (Inherited from [Entity](Entity.md)) |
|  | [IsCWSSourceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a4314eed-319f-dcb5-71df-2c94f905762a.htm) | Gets whether the Entity is a Civil Worksharing source object. A Civil Worksharing source object is a Civil object shared to Shared Space. It is editable and can be updated to Shared Space.  (Inherited from [Entity](Entity.md)) |
|  | [IsPartialReferenceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/230a34c2-321a-1d9e-410f-6b68cd8b9e00.htm) | Gets whether the surface is partial reference surface.  (Inherited from [Entity](Entity.md)) |
|  | [IsReadOnlyReferenceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1b13576f-032f-00cb-6608-e8d296d4aff2.htm) | Gets whether the Entity is a readonly reference object. A readonly reference object is either a data shortcut referece object or a Civil Worksharing reference object.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferencedSourceExisting](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fe81e385-4784-0d7e-5f43-62b35e998727.htm) | For reference object (IsReferenceObject == true), it will try to get its source entity while opening a drawing. This indicates whether the reference object has source entity.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferenceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fe937bd1-a2fb-247f-77dd-bc9792126591.htm) | Gets whether the Entity is a reference object. A reference object is located in another drawing, and linked using a data shortcut or Vault. If the entity is native to the current drawing this property returns false; if it is being referenced via data shortcuts or AutoCAD Vault it returns true.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferenceStale](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/68011554-3b75-81b6-8b4a-d44de36e91c2.htm) | For reference objects (IsReferenceObject == true), gets whether the Entity object's reference is stale.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferenceSubObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ec05972c-a5c2-60a0-4d73-e1e090481e43.htm) | For reference objects (IsReferenceObject == true), gets whether the Entity is a reference subobject. For example, when iterating through the structure of a pipe network referenced from another drawing, this property is true for each entity.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferenceValid](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/14ccd879-453f-ac71-9ee7-9ea6aa76f24f.htm) | For reference objects (IsReferenceObject == true), gets whether the Entity object's reference is valid.  (Inherited from [Entity](Entity.md)) |
|  | [IsUsed](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/58470582-4e3c-e5af-7ca7-6e63c595c5e9.htm) | Gets whether the style is used by other objects in the current drawing.  (Inherited from [Entity](Entity.md)) |
|  | [KnownCapacity](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b53eb075-504a-97fb-82bd-cd7478dbacf9.htm) | Gets or sets the known capacity for pipe networks that contain this data. |
|  | [KnownFlow](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/09f80928-1564-60d0-7270-963283a21f64.htm) | Gets or sets the the known flow to a network part. This value is used by the Analyze Gravity Network command in addition to any flow resulting from a catchment.  (Inherited from [Part](Part.md)) |
|  | [Length](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/14f24aa4-1e5c-9cad-5c86-102fadc74701.htm) | Gets the structure length. |
|  | [Location](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/87a7c9c3-7f23-08d2-b64f-407ce5ea1062.htm) | Gets or sets the location. |
|  | [Material](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/86f680f0-7ce4-04df-938e-481ba46f77d5.htm) | Gets the material defined for this part.  (Inherited from [Part](Part.md)) |
|  | [Name](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7dc1e2a1-e74e-31ec-6828-e32186fb78b4.htm) | Gets part's name.  (Inherited from [Part](Part.md)) |
|  | [NetworkId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5891ffe7-23fd-28a5-d9d0-66105e698c19.htm) | Gets the object id of the network to which this part belongs  (Inherited from [Part](Part.md)) |
|  | [NetworkName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/755b6e1e-e16a-ac8f-6086-f1db4a32bc74.htm) | Gets the name of the network to which this part belongs  (Inherited from [Part](Part.md)) |
|  | [Northing](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/63fcd706-8dea-aeda-8da9-2c23b80fbbfb.htm) | Gets or sets the structure’s northing. |
|  | [Offset](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cbe804fa-c144-ad92-b574-c47b28b2d4ba.htm) | Gets the structure’s offset. |
|  | [OverrideRuleSet](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/445851b6-2b85-42f8-3463-da274eb125de.htm) | Gets or sets whether to use overridden rules.  (Inherited from [Part](Part.md)) |
|  | [ParamsBool](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e587668b-e854-2d75-7ab1-bd97516112b1.htm) | Gets the boolean parameters collection. (Inherited from [Part](Part.md)) |
|  | [ParamsDouble](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ab6656ce-f1cb-17fd-4120-66e24894c149.htm) | Gets the double parameters collection. (Inherited from [Part](Part.md)) |
|  | [ParamsLong](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c81c983f-7184-9011-5a6c-304493b72fd6.htm) | Gets the long parameters collection. (Inherited from [Part](Part.md)) |
|  | [ParamsString](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/bc3f5a34-dc86-6633-9624-7981a28cd55d.htm) | Gets the string parameters collection. (Inherited from [Part](Part.md)) |
|  | [PartData](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f32b2833-7274-0ecf-e9b2-32dcfe409275.htm) | Gets or sets the part data record.  (Inherited from [Part](Part.md)) |
|  | [PartDefId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/83cd54f0-46a4-ff8b-3898-f6b12909506a.htm) | Gets the object id of PartDef.  (Inherited from [Part](Part.md)) |
|  | [PartDescription](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8a688e74-2081-6689-8d8a-860f9ea156a2.htm) | Gets the part’s description in content catalog.  (Inherited from [Part](Part.md)) |
|  | [PartFamilyId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cd8c23d9-cc7c-ecc0-372c-0eef3e766f51.htm) | Gets the part family Id  (Inherited from [Part](Part.md)) |
|  | [PartFamilyName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2a7a6dd3-11ad-6216-c6e0-79c8760c5638.htm) | Gets the part family name  (Inherited from [Part](Part.md)) |
|  | [PartSizeName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b0a76a38-e4d9-e341-9345-3071a908ec08.htm) | Gets the part size name.  (Inherited from [Part](Part.md)) |
|  | [PartSubType](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/bf5ab4bf-da1e-180b-a184-cc7b72f959a9.htm) | Gets the part’s subtype.  (Inherited from [Part](Part.md)) |
|  | [PartType](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/804068fb-1a2b-d9ad-82f7-51274a928efa.htm) | Gets the type of the network park. (Inherited from [Part](Part.md)) |
|  | [PipeCenterDepth](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/66726f80-91b0-69b1-f862-525bcbc2607d.htm) | Gets the center depth of the pipe. |
|  | [PipeInnerDiameterOrWidth](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ef156265-8687-0244-b4a6-cea7a0a9d087.htm) | Gets the inner diameter or inner width of the pipe. |
|  | [PipeInvertDepth](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/81ed2b69-62f9-a84b-70bb-6de77bca4c0f.htm) | Gets the invert depth. |
|  | [PipeLowestBottomDepth](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/acb46e12-d32f-04ff-77a6-681660340a52.htm) | Gets the lowest bottom depth of a pipe. |
|  | [PipeOuterBottomDepth](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a5ebea2e-520c-8c1a-aa6f-59b0c1108cab.htm) | Gets the outer bottom pipe depth. |
|  | [PipeOuterTopDepth](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/414a7eb8-c190-6160-2028-c34645889476.htm) | Gets the outer top pipe depth. |
|  | [PipeUpperTopDepth](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/471d5cb3-5c58-917b-5003-4512a102477f.htm) | Gets the upper top depth of a pipe. |
|  | [PipeWallThickness](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0404d5b6-8eab-f5ef-90c1-ba418c788d1c.htm) | Gets the pipe wall thickness. |
|  | [Position](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/3b3edd9a-cd13-00d3-1522-5603e80620c9.htm) | Gets or sets the position of the network part.  (Inherited from [Part](Part.md)) |
|  | [ProfileViewPartId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1f24149a-c665-8ba1-fc74-35320eeb53f7.htm) | Gets the object id of the part's counterpart in profile views.  (Inherited from [Part](Part.md)) |
|  | [RefAlignmentId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0e54b686-f10d-15cc-d0fb-f8fd85471c32.htm) | Gets or sets the object id of the alignment which this part references.  (Inherited from [Part](Part.md)) |
|  | [RefAlignmentName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8ebbab0e-f80c-c726-905d-361d57c5f97a.htm) | Gets the name of the alignment which this part references  (Inherited from [Part](Part.md)) |
|  | [RefSurfaceId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fef93618-93a2-7130-3a1e-7ba1e66988f4.htm) | Gets or sets the object id of the surface that this part references.  (Inherited from [Part](Part.md)) |
|  | [RefSurfaceName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/43b8e01b-7916-b2a3-672c-02f02ec63330.htm) | Gets the name of the surface which this part references.  (Inherited from [Part](Part.md)) |
|  | [RimElevation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/922119ef-fc61-efd2-602d-c2c932420bfd.htm) | Gets or sets the rim elevation. |
|  | [RimToSumpHeight](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0a8a40a9-62cf-1dfc-38c6-37770c8f5ea2.htm) | Gets or sets the distance between the sump to the structure’s rim. |
|  | [Rotation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a43f01b2-8452-2555-60d9-34ee69ad1286.htm) | Gets or sets the structure rotation. |
|  | [RuleSetStyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f9bb34c6-3f63-756b-2977-3c77fe170430.htm) | Gets or sets the object id of RuleSetStyle.  (Inherited from [Part](Part.md)) |
|  | [RuleSetStyleName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ba567f15-3301-8d6d-e906-a90849967e63.htm) | Gets or sets RuleSetStyle by name.  (Inherited from [Part](Part.md)) |
|  | [SectionViewPartId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2d32b6ca-c87b-f021-bc39-f4a5db355923.htm) | Gets the object id of the part's counterpart in section views.  (Inherited from [Part](Part.md)) |
|  | [ShowToolTip](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c92ebb30-3209-0eb4-00f6-5fe43986f900.htm) | Gets or sets whether to show tooltips for the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [Solid3dBody](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c89ab82e-a5eb-e04d-6c95-d9432fbb3c10.htm) | Gets the 3d solid body of the part.  (Inherited from [Part](Part.md)) |
|  | [Station](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/355d3895-8839-1adc-3237-e00f93574a17.htm) | Gets the structure’s station. |
|  | [StructureType](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7e5b8f8b-1ffa-37d1-cf23-eca570cadb45.htm) | Gets or sets the pipe network structure type for the structure. |
|  | [StyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5db236e5-1bb4-a52a-d7ce-f6839f45a7b5.htm) | Sets the styleId of Structure.  (Overrides [EntityStyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8ca3cbb7-8f41-cfb4-e030-d60289478846.htm)) |
|  | [StyleName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1b642b40-2d4b-1d6b-ed7d-97cd645ade91.htm) | Gets or sets the Entity object's style name.  (Inherited from [Entity](Entity.md)) |
|  | [SumpDepth](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e5dfb4a8-f63f-2183-2a5b-6ee5312fe477.htm) | Gets or sets the sump depth. |
|  | [SumpElevation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1f16e838-3613-1290-4c86-a60f07591557.htm) | Gets or sets the sump elevation. |
|  | [SurfaceAdjustmentValue](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7f5a8257-923b-a3b4-0221-2cc8c2d30646.htm) | Gets or sets the surface adjustment value |
|  | [SurfaceElevationAtInsertionPoint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7cd659ac-a7d7-fe17-f243-a32b6e8a7fc5.htm) | Gets the inner diameter or inner width of the pipe. |
|  | [SurfaceId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4f37f7ca-a4b7-338d-1861-ba77f00ee84a.htm) | **Obsolete.**  Gets or sets the object id of the surface that this part references.  (Inherited from [Part](Part.md)) |
|  | [VerticalPipeClearance](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/3ca950e9-23ca-5ea8-d301-a2e58cfaee39.htm) | Gets the clearance required from the top outside of the highest pipe connected to the structure, to the rim. |
|  | [WallThickness](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b25bf5cc-5963-6196-4690-246ede46d48d.htm) | Gets the wall thickness for this structure, measured from the inside edge of the structure to the outside edge of the structure.  (Inherited from [Part](Part.md)) |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [AddToProfileView](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9f876ccd-a13f-a932-f07f-50bb0a4ff3e0.htm) | Draws the part into the specified profile view.  (Inherited from [Part](Part.md)) |
|  | [AddToSectionView](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b2c25eb8-87b0-3ce8-7be2-ba11208b1353.htm) | Draws the part into the specified section view.  (Inherited from [Part](Part.md)) |
|  | [ApplyRules](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ec3e3cbd-8ebd-a873-92a7-7caa93cce281.htm) | Applies rules.  (Inherited from [Part](Part.md)) |
|  | [ComputeFingerPrint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cb83fa6b-3ad5-fb58-59d8-b6d75ecc0da9.htm) | Compute FingerPrint of the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [ConnectToPipe](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/16d4ad01-54c9-e147-8d4d-8a4a2e3bcabf.htm) | Connect this structure to the specified pipe. |
|  | [Disconnect](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/04a39d00-1c66-624e-2cb0-f26caef9f5f9.htm) | Disconnect from a pipe. |
|  | [GetAvailableStructureLabelIds](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7efce908-2819-664c-4bf5-9c28da7cbbb0.htm) | Gets an ObjectIdCollection of StructureLabels on the Structure. |
|  | [GetConnectedCatchmentIds](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/12855009-540d-8adc-f579-50646ede6b38.htm) | Gets the objectId collection of all connected catchments. |
|  | [GetConnectedPipeNames](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/58c5b0ba-f484-42ff-9c1f-cb43e203f19f.htm) | Gets all the connected pipe names. |
|  | [GetConnectedPressurePipeIds](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a3eee89c-2a78-9797-1860-b6b45a3275c9.htm) | Gets the object id collection of all connected pressure pipes. |
|  | [GetLabelIds](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ccd780ab-04cb-c49f-2620-53a5393ad05b.htm) | **Obsolete.**  Gets an ObjectIdCollection of labels on the Structure. |
|  | [GetOverriddenRuleIds](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/833fdcd2-2c2b-8b8c-ab1c-e9555c7a1c3d.htm) | Gets the overridden Rule ids which this part contains.  (Inherited from [Part](Part.md)) |
|  | [GetPartSizeId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/94913c42-0eee-bb34-80a4-823a020f07e5.htm) | Gets ObjectId of the [PartSize](../Autodesk.Civil.DatabaseServices.Styles/PartSize.md) that is used to create this part.  (Inherited from [Part](Part.md)) |
|  | [GetProfileViewsDisplayingMe](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/307afdd4-7ad4-d57f-c273-a0d54d9222fe.htm) | Gets the object id collection of all the profile views in which this part was drawn.  (Inherited from [Part](Part.md)) |
|  | [GetReferenceInfo](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e00188ee-9ed6-8663-c7f5-cbc64fdc2399.htm) | For Data Shortcut reference entity (IsReferenceObject == true), gets the entity's reference information.  (Inherited from [Entity](Entity.md)) |
|  | [GetSectionViewsDisplayingMe](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b27e196e-dec5-a142-07b3-9600fde90892.htm) | Gets the object id collection of all the section views in which this part was drawn.  (Inherited from [Part](Part.md)) |
|  | [IsConnectedPipeFlowingIn](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9eca00b7-b191-7a92-bb38-1a712a58c55a.htm) | Determines if the connected pipe is flowing into the structure |
|  | [IsConnectedPipeFlowingOut](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1d6f7941-4f01-63c7-d477-0c12eb62e0b4.htm) | Determines if the connected pipe is flowing out of the structure |
|  | [IsPointInsideStructureRegion](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/14b9e3e3-94ff-60a4-75ea-9a4ab33f09df.htm) | Returns true if the point is within the structure region. |
|  | [RemoveFromAllProfileViews](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/89584fed-fed0-c39b-4b62-9e5c56b134f8.htm) | Remove the part from all the profile views in which it is drawn.  (Inherited from [Part](Part.md)) |
|  | [RemoveFromAllSectionViews](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b795fc16-6900-7df7-39fb-fd33366a46b7.htm) | Removes the part from all the section views in which it is drawn.  (Inherited from [Part](Part.md)) |
|  | [RemoveFromProfileView](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7dab8abd-b713-0073-46fc-63bb13f072bf.htm) | Remove the part from the specified profile view in which it is drawn.  (Inherited from [Part](Part.md)) |
|  | [RemoveFromSectionView](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5924a225-3128-ed1f-c36d-83d4560dcf42.htm) | Removes the part from the specified section view in which it is drawn.  (Inherited from [Part](Part.md)) |
|  | [ResizeByPipeDepths](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/db8f4112-6e96-5212-5794-d5fe368f6935.htm) | Resize the structure by pipe depths. |
|  | [ResizeJunctionStructure](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fff159fd-ec2f-f8ed-f930-6493dd281952.htm) | Resize the Junction structure by rim and sump elevations. |
|  | [SwapPartFamilyAndSize](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/72fa5a51-22f1-7d1c-da12-3c68a3aac004.htm) | Swaps the part family and size.  (Inherited from [Part](Part.md)) |

## Remarks

Structures represent physical objects such as manholes, catch basins, and headwalls. Any number of Pipe objects can connect with a Structure. A Structure is created by using the AddStructure () method in a Network object.

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
