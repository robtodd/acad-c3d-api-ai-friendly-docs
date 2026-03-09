The base class for all style collections.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      TreeOidWrapper\
        [Autodesk.Civil.DatabaseServicesTreeNodeCollectionBase](../Autodesk.Civil.DatabaseServices/TreeNodeCollectionBase.md)\
          Autodesk.Civil.DatabaseServices.StylesStyleCollectionBase\
            [More](#fullInheritance)\
\
**Namespace:** [Autodesk.Civil.DatabaseServices.Styles](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public abstract class StyleCollectionBase : TreeNodeCollectionBase
```

#### VB

```
Public MustInherit Class StyleCollectionBase
	Inherits TreeNodeCollectionBase
```

#### C++

```
public ref class StyleCollectionBase abstract : public TreeNodeCollectionBase
```

The StyleCollectionBase type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Count](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/518e0884-053b-82fc-a28a-347f89c5402e.htm) | Gets the number of objects in the collection.  (Inherited from [TreeNodeCollectionBase](../Autodesk.Civil.DatabaseServices/TreeNodeCollectionBase.md)) |
|  | [ItemInt32](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/bd46a000-13a1-9956-dd9a-31340f0acd4b.htm) | (Overrides [TreeNodeCollectionBaseItemInt32](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/40a9cefd-5c16-f1cd-8e0c-52ffac86b2ad.htm)) |
|  | [ItemString](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/142a14d2-6cb5-f8a1-e1c3-f09ba450fec6.htm) | (Overrides [TreeNodeCollectionBaseItemString](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/86410d85-a49a-52a5-c1b4-c3594ee1a0a6.htm)) |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Add](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/06c40d96-fad7-de52-bad9-a988221100a7.htm) | Creates a new style object, adds it to the collection, and returns an ObjectId for the object.  (Overrides [TreeNodeCollectionBaseAdd(String)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7e42d025-8193-eb47-f4b4-5f7cd7f8437f.htm)) |
|  | [Contains(ObjectId)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fa461ea4-8267-72c8-47a9-48e78ccaed23.htm) | Determines whether an element specified by ObjectId is in the collection.  (Inherited from [TreeNodeCollectionBase](../Autodesk.Civil.DatabaseServices/TreeNodeCollectionBase.md)) |
|  | [Contains(String)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/63e37e8d-09a6-8ec7-a2a7-d9762341c7c4.htm) | Determines whether an element is in the collection by its name.  (Inherited from [TreeNodeCollectionBase](../Autodesk.Civil.DatabaseServices/TreeNodeCollectionBase.md)) |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/3080b469-c675-e941-dda9-6a7a6268396f.htm) | Implements the method declared in the IEnumerable<T> interface. This method returns an enumerator for this collection.  (Inherited from [TreeNodeCollectionBase](../Autodesk.Civil.DatabaseServices/TreeNodeCollectionBase.md)) |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8b60ac0a-626c-baa6-26d5-87d2313ef7ef.htm) | Implements the method declared in the IEnumerable interface. This method returns an enumerator for this collection.  (Inherited from [TreeNodeCollectionBase](../Autodesk.Civil.DatabaseServices/TreeNodeCollectionBase.md)) |
|  | [Remove(Int32)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/92d5da7c-3444-8580-3f7c-1345864ae48d.htm) | Removes a style by index from the collection.  (Overrides [TreeNodeCollectionBaseRemove(Int32)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f2ecd500-b6cc-8c74-b562-7e2ec342573e.htm)) |
|  | [Remove(String)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5d4bc727-59cb-e764-8308-141a65fd486d.htm) | Removes a style by name from the collection.  (Overrides [TreeNodeCollectionBaseRemove(String)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8300fa06-75ae-a9c6-1e5e-baa6bab6b797.htm)) |
|  | [Remove(StyleBase)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/088e44ef-49c2-5a29-ee90-204bf1ad9efc.htm) | **Obsolete.**  Removes a style by Object from the collection. |
|  | [ToObjectIds](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e538479d-d035-dd0f-06ab-9aef81e94801.htm) | Gets the objectId collection of all objects in this collection.  (Inherited from [TreeNodeCollectionBase](../Autodesk.Civil.DatabaseServices/TreeNodeCollectionBase.md)) |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices.Styles Namespace](_index.md)

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      TreeOidWrapper\
        [Autodesk.Civil.DatabaseServicesTreeNodeCollectionBase](../Autodesk.Civil.DatabaseServices/TreeNodeCollectionBase.md)\
          Autodesk.Civil.DatabaseServices.StylesStyleCollectionBase\
            [Autodesk.Civil.DatabaseServices.StylesAlignmentDesignCheckSetCollection](AlignmentDesignCheckSetCollection.md)\
            [Autodesk.Civil.DatabaseServices.StylesAlignmentLabelSetStyleCollection](AlignmentLabelSetStyleCollection.md)\
            [Autodesk.Civil.DatabaseServices.StylesAlignmentStyleCollection](AlignmentStyleCollection.md)\
            [Autodesk.Civil.DatabaseServices.StylesAssemblyStyleCollection](AssemblyStyleCollection.md)\
            [Autodesk.Civil.DatabaseServices.StylesBandStyleCollection](BandStyleCollection.md)\
            [Autodesk.Civil.DatabaseServices.StylesBuildingSiteStyleCollection](BuildingSiteStyleCollection.md)\
            [Autodesk.Civil.DatabaseServices.StylesCantViewStyleCollection](CantViewStyleCollection.md)\
            [Autodesk.Civil.DatabaseServices.StylesCatchmentStyleCollection](CatchmentStyleCollection.md)\
            [Autodesk.Civil.DatabaseServices.StylesCodeSetStyleCollection](CodeSetStyleCollection.md)\
            [Autodesk.Civil.DatabaseServices.StylesCorridorStyleCollection](CorridorStyleCollection.md)\
            [Autodesk.Civil.DatabaseServices.StylesFeatureLineStyleCollection](FeatureLineStyleCollection.md)\
            [Autodesk.Civil.DatabaseServices.StylesGradingCriteriaSetCollection](GradingCriteriaSetCollection.md)\
            [Autodesk.Civil.DatabaseServices.StylesGradingStyleCollection](GradingStyleCollection.md)\
            [Autodesk.Civil.DatabaseServices.StylesGroupPlotStyleCollection](GroupPlotStyleCollection.md)\
            [Autodesk.Civil.DatabaseServices.StylesInterferenceStyleCollection](InterferenceStyleCollection.md)\
            [Autodesk.Civil.DatabaseServices.StylesIntersectionStyleCollection](IntersectionStyleCollection.md)\
            [Autodesk.Civil.DatabaseServices.StylesLabelStyleCollection](LabelStyleCollection.md)\
            [Autodesk.Civil.DatabaseServices.StylesLinkStyleCollection](LinkStyleCollection.md)\
            [Autodesk.Civil.DatabaseServices.StylesMarkerStyleCollection](MarkerStyleCollection.md)\
            [Autodesk.Civil.DatabaseServices.StylesMassHaulLineStyleCollection](MassHaulLineStyleCollection.md)\
            [Autodesk.Civil.DatabaseServices.StylesMassHaulViewStyleCollection](MassHaulViewStyleCollection.md)\
            [Autodesk.Civil.DatabaseServices.StylesMatchLineStyleCollection](MatchLineStyleCollection.md)\
            [Autodesk.Civil.DatabaseServices.StylesParcelStyleCollection](ParcelStyleCollection.md)\
            [Autodesk.Civil.DatabaseServices.StylesPartsListCollection](PartsListCollection.md)\
            [Autodesk.Civil.DatabaseServices.StylesPipeRuleSetStyleCollection](PipeRuleSetStyleCollection.md)\
            [Autodesk.Civil.DatabaseServices.StylesPipeStyleCollection](PipeStyleCollection.md)\
            [Autodesk.Civil.DatabaseServices.StylesPointCloudStyleCollection](PointCloudStyleCollection.md)\
            [Autodesk.Civil.DatabaseServices.StylesPointStyleCollection](PointStyleCollection.md)\
            [Autodesk.Civil.DatabaseServices.StylesPressureAppurtenanceStyleCollection](PressureAppurtenanceStyleCollection.md)\
            [Autodesk.Civil.DatabaseServices.StylesPressureFittingStyleCollection](PressureFittingStyleCollection.md)\
            [Autodesk.Civil.DatabaseServices.StylesPressurePartListCollection](PressurePartListCollection.md)\
            [Autodesk.Civil.DatabaseServices.StylesPressurePipeStyleCollection](PressurePipeStyleCollection.md)\
            [Autodesk.Civil.DatabaseServices.StylesProfileDesignCheckSetCollection](ProfileDesignCheckSetCollection.md)\
            [Autodesk.Civil.DatabaseServices.StylesProfileLabelSetStyleCollection](ProfileLabelSetStyleCollection.md)\
            [Autodesk.Civil.DatabaseServices.StylesProfileStyleCollection](ProfileStyleCollection.md)\
            [Autodesk.Civil.DatabaseServices.StylesProfileViewBandSetStyleCollection](ProfileViewBandSetStyleCollection.md)\
            [Autodesk.Civil.DatabaseServices.StylesProfileViewStyleCollection](ProfileViewStyleCollection.md)\
            [Autodesk.Civil.DatabaseServices.StylesProjectionStyleCollection](ProjectionStyleCollection.md)\
            [Autodesk.Civil.DatabaseServices.StylesQuantityTakeoffCriteriaCollection](QuantityTakeoffCriteriaCollection.md)\
            [Autodesk.Civil.DatabaseServices.StylesSampleLineStyleCollection](SampleLineStyleCollection.md)\
            [Autodesk.Civil.DatabaseServices.StylesSectionLabelSetStyleCollection](SectionLabelSetStyleCollection.md)\
            [Autodesk.Civil.DatabaseServices.StylesSectionStyleCollection](SectionStyleCollection.md)\
            [Autodesk.Civil.DatabaseServices.StylesSectionViewBandSetStyleCollection](SectionViewBandSetStyleCollection.md)\
            [Autodesk.Civil.DatabaseServices.StylesSectionViewStyleCollection](SectionViewStyleCollection.md)\
            [Autodesk.Civil.DatabaseServices.StylesShapeStyleCollection](ShapeStyleCollection.md)\
            [Autodesk.Civil.DatabaseServices.StylesSheetStyleCollection](SheetStyleCollection.md)\
            [Autodesk.Civil.DatabaseServices.StylesSlopePatternStyleCollection](SlopePatternStyleCollection.md)\
            [Autodesk.Civil.DatabaseServices.StylesStructureRuleSetStyleCollection](StructureRuleSetStyleCollection.md)\
            [Autodesk.Civil.DatabaseServices.StylesStructureStyleCollection](StructureStyleCollection.md)\
            [Autodesk.Civil.DatabaseServices.StylesSuperelevationViewStyleCollection](SuperelevationViewStyleCollection.md)\
            [Autodesk.Civil.DatabaseServices.StylesSurfaceStyleCollection](SurfaceStyleCollection.md)\
            [Autodesk.Civil.DatabaseServices.StylesSurveyFigureStyleCollection](SurveyFigureStyleCollection.md)\
            [Autodesk.Civil.DatabaseServices.StylesSurveyNetworkStyleCollection](SurveyNetworkStyleCollection.md)\
            [Autodesk.Civil.DatabaseServices.StylesTableStyleCollection](TableStyleCollection.md)\
            [Autodesk.Civil.DatabaseServices.StylesViewFrameStyleCollection](ViewFrameStyleCollection.md)\
